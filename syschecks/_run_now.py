"""Run Now: start an immediate check run, read it back, and wait for its result.

Hand-written, not generated (like ``_streaming.py``). ``scripts/gen_facade.py`` wires these
functions into ``sc.checks`` in place of the generated ``run_check_now`` / ``get_check_run``,
because the generated code cannot report a 429 usefully: ``POST /run-now`` documents 429
without a body schema, so the generated ``sync`` returns ``None`` for it, and
``GET /runs/{run_id}`` raises ``UnexpectedStatus`` without the ``Retry-After`` header.

Server contract (``POST /api/checks/{check_id}/run-now``):

- 200 returns a run (``CheckRunNowResponse``): ``run_id``, ``status`` (``queued``),
  ``requested_at``, ``deadline_at`` and, for checks run by geo locations or private agents,
  ``locations`` (how many of them will run it).
- 429 with ``Retry-After`` (seconds) when the check is cooling down, a previous run is still
  pending, the per-user limit (5 a minute) or the per-organization limit (30 a minute) is hit.
- ``GET /api/checks/{check_id}/runs/{run_id}`` (30 a minute) reports ``queued``, ``running`` or
  the terminal ``succeeded`` (``result`` set), ``failed`` or ``timeout`` (``error`` set).
"""
from __future__ import annotations

import asyncio
import json
import re
import time
from typing import Any

from ._sdk.api.checks import get_check_run as _get_check_run
from ._sdk.api.checks import run_check_now as _run_check_now
from ._sdk.errors import UnexpectedStatus
from ._sdk.models.check_run_now_response import CheckRunNowResponse
from ._sdk.models.check_run_response import CheckRunResponse
from ._sdk.models.http_validation_error import HTTPValidationError

TERMINAL_STATUSES = frozenset({"succeeded", "failed", "timeout"})
# The server times a run out at its deadline_at (3 minutes for checks run by agents).
DEFAULT_WAIT_TIMEOUT = 240.0
# GET /runs/{run_id} is limited to 30 requests a minute per user: a shorter poll_interval is
# raised to this floor, so a single wait never polls faster than 20 a minute.
DEFAULT_POLL_INTERVAL = 3.0
MIN_POLL_INTERVAL = 3.0

_IN_SECONDS = re.compile(r"in (\d+) seconds")

# Indirection so tests can replace the clocks without real waiting.
_sleep = time.sleep
_asleep = asyncio.sleep
_monotonic = time.monotonic


class RateLimitedError(UnexpectedStatus):
    """HTTP 429: a Run Now cooldown, a pending run, or a request rate limit.

    ``retry_after`` is the number of seconds to wait before retrying (from the ``Retry-After``
    header, or the response body when the header is missing), or ``None`` when the server gave
    none. ``detail`` is the server's message. It subclasses ``SyschecksError``, so existing
    ``except SyschecksError`` handlers still catch it.
    """

    def __init__(self, status_code: int, content: bytes, retry_after: int | None, detail: str | None):
        super().__init__(status_code, content)
        self.retry_after = retry_after
        self.detail = detail


class CheckRunWaitTimeout(TimeoutError):
    """``wait_for_check_run`` gave up before the run reached a terminal status.

    ``run`` is the last state read (``None`` if no read succeeded).
    """

    def __init__(self, message: str, run: CheckRunResponse | None):
        super().__init__(message)
        self.run = run


def _body(response) -> dict:
    try:
        data = json.loads(response.content or b"{}")
    except ValueError:
        return {}
    return data if isinstance(data, dict) else {}


def _rate_limited(response) -> RateLimitedError:
    body = _body(response)
    detail = body.get("detail") if isinstance(body.get("detail"), str) else None
    retry_after = None
    for raw in (response.headers.get("retry-after"), body.get("retry_after")):
        try:
            retry_after = int(raw)
            break
        except (TypeError, ValueError):
            continue
    if retry_after is None and detail:
        match = _IN_SECONDS.search(detail)
        if match:
            retry_after = int(match.group(1))
    return RateLimitedError(response.status_code, response.content, retry_after, detail)


def _finish(mod, client, response):
    if response.status_code == 429:
        raise _rate_limited(response)
    return mod._build_response(client=client, response=response).parsed


def _status(run) -> str | None:
    status = getattr(run, "status", None)
    return getattr(status, "value", status)


def run_check_now(client, check_id: int) -> CheckRunNowResponse | HTTPValidationError | None:
    response = client.get_httpx_client().request(**_run_check_now._get_kwargs(check_id=check_id))
    return _finish(_run_check_now, client, response)


async def arun_check_now(client, check_id: int) -> CheckRunNowResponse | HTTPValidationError | None:
    response = await client.get_async_httpx_client().request(**_run_check_now._get_kwargs(check_id=check_id))
    return _finish(_run_check_now, client, response)


def get_check_run(client, check_id: int, run_id: str) -> CheckRunResponse | HTTPValidationError | None:
    response = client.get_httpx_client().request(**_get_check_run._get_kwargs(check_id=check_id, run_id=run_id))
    return _finish(_get_check_run, client, response)


async def aget_check_run(client, check_id: int, run_id: str) -> CheckRunResponse | HTTPValidationError | None:
    response = await client.get_async_httpx_client().request(
        **_get_check_run._get_kwargs(check_id=check_id, run_id=run_id)
    )
    return _finish(_get_check_run, client, response)


def _next_delay(exc: RateLimitedError | None, poll_interval: float) -> float:
    if exc is not None and exc.retry_after:
        return max(poll_interval, float(exc.retry_after))
    return poll_interval


def _timed_out(check_id: int, run_id: str, timeout: float, last: Any) -> CheckRunWaitTimeout:
    status = _status(last) or "unknown"
    return CheckRunWaitTimeout(
        f"Run {run_id} of check {check_id} did not finish within {timeout:g} s (last status: {status})",
        last if isinstance(last, CheckRunResponse) else None,
    )


def wait_for_check_run(
    client,
    check_id: int,
    run_id: str,
    *,
    timeout: float = DEFAULT_WAIT_TIMEOUT,
    poll_interval: float = DEFAULT_POLL_INTERVAL,
) -> CheckRunResponse:
    poll_interval = max(poll_interval, MIN_POLL_INTERVAL)
    deadline = _monotonic() + timeout
    last = None
    while True:
        limited = None
        try:
            run = get_check_run(client, check_id, run_id)
        except RateLimitedError as exc:  # the poll itself hit 30/minute: wait as told
            limited = exc
        else:
            if isinstance(run, CheckRunResponse):
                last = run
                if _status(run) in TERMINAL_STATUSES:
                    return run
        delay = _next_delay(limited, poll_interval)
        if _monotonic() + delay > deadline:
            raise _timed_out(check_id, run_id, timeout, last)
        _sleep(delay)


async def await_for_check_run(
    client,
    check_id: int,
    run_id: str,
    *,
    timeout: float = DEFAULT_WAIT_TIMEOUT,
    poll_interval: float = DEFAULT_POLL_INTERVAL,
) -> CheckRunResponse:
    poll_interval = max(poll_interval, MIN_POLL_INTERVAL)
    deadline = _monotonic() + timeout
    last = None
    while True:
        limited = None
        try:
            run = await aget_check_run(client, check_id, run_id)
        except RateLimitedError as exc:
            limited = exc
        else:
            if isinstance(run, CheckRunResponse):
                last = run
                if _status(run) in TERMINAL_STATUSES:
                    return run
        delay = _next_delay(limited, poll_interval)
        if _monotonic() + delay > deadline:
            raise _timed_out(check_id, run_id, timeout, last)
        await _asleep(delay)
