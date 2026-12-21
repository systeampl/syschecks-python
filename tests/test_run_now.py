"""Run Now: run_check_now / get_check_run / wait_for_check_run and RateLimitedError (429)."""
from __future__ import annotations

import asyncio

import httpx
import pytest

import syschecks
from syschecks import (
    AsyncSyschecksClient,
    CheckRunWaitTimeout,
    RateLimitedError,
    SyschecksClient,
    SyschecksError,
    _run_now,
)

RUN_ID = "0b6f2a3e-7d1c-4c8e-9a51-2f4d1e0c9b77"


def _client(handler) -> SyschecksClient:
    return SyschecksClient(
        base_url="https://api.example.com",
        token="pat_test_token",
        httpx_args={"transport": httpx.MockTransport(handler)},
    )


def _async_client(handler) -> AsyncSyschecksClient:
    return AsyncSyschecksClient(
        base_url="https://api.example.com",
        token="pat_test_token",
        httpx_args={"transport": httpx.MockTransport(handler)},
    )


def _queued(**extra) -> dict:
    return {
        "queued": True,
        "check_id": 42,
        "check_type": "uptime",
        "run_id": RUN_ID,
        "status": "queued",
        "requested_at": "2026-12-21T10:00:00Z",
        "deadline_at": "2026-12-21T10:03:00Z",
        **extra,
    }


def _run(status: str, **extra) -> dict:
    return {
        "run_id": RUN_ID,
        "check_id": 42,
        "status": status,
        "requested_at": "2026-12-21T10:00:00Z",
        "deadline_at": "2026-12-21T10:03:00Z",
        **extra,
    }


@pytest.fixture
def fake_clock(monkeypatch):
    """Replace the module's sleep/monotonic so waits take no real time."""
    state = {"now": 0.0, "sleeps": []}

    def sleep(seconds):
        state["sleeps"].append(seconds)
        state["now"] += seconds

    async def asleep(seconds):
        sleep(seconds)

    monkeypatch.setattr(_run_now, "_sleep", sleep)
    monkeypatch.setattr(_run_now, "_asleep", asleep)
    monkeypatch.setattr(_run_now, "_monotonic", lambda: state["now"])
    return state


def test_public_exports():
    assert issubclass(RateLimitedError, SyschecksError)
    assert issubclass(CheckRunWaitTimeout, TimeoutError)
    assert {"RateLimitedError", "CheckRunWaitTimeout"} <= set(syschecks.__all__)


def test_run_check_now_posts_and_returns_the_run_with_locations():
    seen = {}

    def handler(req: httpx.Request) -> httpx.Response:
        seen["method"], seen["path"] = req.method, req.url.path
        seen["auth"] = req.headers.get("authorization")
        return httpx.Response(200, json=_queued(locations=5))

    run = _client(handler).checks.run_check_now(42)

    assert seen == {"method": "POST", "path": "/api/checks/42/run-now", "auth": "Bearer pat_test_token"}
    assert run.run_id == RUN_ID
    assert run.status == "queued"
    assert run.locations == 5


def test_run_check_now_celery_check_has_null_locations():
    # The server sends "locations": null for checks it runs itself (not on agents).
    run = _client(lambda req: httpx.Response(200, json=_queued(locations=None))).checks.run_check_now(42)
    assert run.locations is None


@pytest.mark.parametrize(
    "detail",
    [
        "Your current plan runs this check at most every 60 seconds. Try again in 17 seconds.",
        "This check runs on its monitoring locations at most once every 60 seconds on demand, "
        "and not while a previous run is pending. Try again in 17 seconds.",
        "Your organization has run checks on demand too often. Try again in 17 seconds.",
    ],
)
def test_run_check_now_429_raises_rate_limited_with_retry_after(detail):
    def handler(req):
        return httpx.Response(429, json={"detail": detail}, headers={"Retry-After": "17"})

    with pytest.raises(RateLimitedError) as exc:
        _client(handler).checks.run_check_now(42)
    assert exc.value.status_code == 429
    assert exc.value.retry_after == 17
    assert exc.value.detail == detail


def test_429_from_the_per_user_limiter_uses_its_body_when_the_header_is_missing():
    body = {"error": "rate_limit_exceeded", "detail": "Rate limit exceeded: 5 per 1 minute", "retry_after": 42}
    with pytest.raises(RateLimitedError) as exc:
        _client(lambda req: httpx.Response(429, json=body)).checks.run_check_now(42)
    assert exc.value.retry_after == 42


def test_429_retry_after_parsed_from_detail_as_last_resort():
    body = {"detail": "Try again in 9 seconds."}
    with pytest.raises(RateLimitedError) as exc:
        _client(lambda req: httpx.Response(429, json=body)).checks.run_check_now(42)
    assert exc.value.retry_after == 9


def test_other_errors_still_raise_syschecks_error():
    def handler(req):
        return httpx.Response(400, json={"detail": "Heartbeat checks cannot be run manually"})

    with pytest.raises(SyschecksError) as exc:
        _client(handler).checks.run_check_now(42)
    assert not isinstance(exc.value, RateLimitedError)
    assert exc.value.status_code == 400


def test_get_check_run_reads_the_run():
    def handler(req):
        assert req.method == "GET"
        assert req.url.path == f"/api/checks/42/runs/{RUN_ID}"
        return httpx.Response(200, json=_run("succeeded", result={"status": "up", "response_time_ms": 120}))

    run = _client(handler).checks.get_check_run(42, RUN_ID)
    assert run.status == "succeeded"
    assert run.result.status == "up"
    assert run.result.response_time_ms == 120


def test_get_check_run_429_raises_rate_limited():
    def handler(req):
        return httpx.Response(429, json={"detail": "Rate limit exceeded: 30 per 1 minute"}, headers={"Retry-After": "4"})

    with pytest.raises(RateLimitedError) as exc:
        _client(handler).checks.get_check_run(42, RUN_ID)
    assert exc.value.retry_after == 4


def test_wait_for_check_run_polls_until_terminal(fake_clock):
    states = iter([_run("queued"), _run("running"), _run("succeeded", result={"status": "down", "message": "503"})])
    calls = []

    def handler(req):
        calls.append(req.url.path)
        return httpx.Response(200, json=next(states))

    run = _client(handler).checks.wait_for_check_run(42, RUN_ID, poll_interval=3)
    assert run.status == "succeeded"
    assert run.result.status == "down"
    assert len(calls) == 3
    assert fake_clock["sleeps"] == [3, 3]


@pytest.mark.parametrize("terminal", ["failed", "timeout"])
def test_wait_for_check_run_returns_failed_and_timeout_runs(fake_clock, terminal):
    error = "No monitoring location reported a result within 3 minutes."
    handler = lambda req: httpx.Response(200, json=_run(terminal, error=error))  # noqa: E731
    run = _client(handler).checks.wait_for_check_run(42, RUN_ID)
    assert run.status == terminal
    assert run.error == error
    assert fake_clock["sleeps"] == []


def test_wait_for_check_run_backs_off_on_poll_429(fake_clock):
    responses = iter(
        [
            httpx.Response(429, json={"detail": "Rate limit exceeded"}, headers={"Retry-After": "10"}),
            httpx.Response(200, json=_run("succeeded", result={"status": "up"})),
        ]
    )
    run = _client(lambda req: next(responses)).checks.wait_for_check_run(42, RUN_ID, poll_interval=3)
    assert run.status == "succeeded"
    assert fake_clock["sleeps"] == [10]


@pytest.mark.parametrize("requested", [0, 0.5, 1, 2.9])
def test_wait_for_check_run_never_polls_faster_than_the_floor(fake_clock, requested):
    states = iter([_run("running"), _run("running"), _run("succeeded", result={"status": "up"})])
    run = _client(lambda req: httpx.Response(200, json=next(states))).checks.wait_for_check_run(
        42, RUN_ID, poll_interval=requested
    )
    assert run.status == "succeeded"
    assert fake_clock["sleeps"] == [_run_now.MIN_POLL_INTERVAL] * 2


def test_wait_keeps_polling_through_repeated_poll_429s(fake_clock):
    limited = httpx.Response(429, json={"detail": "Rate limit exceeded: 30 per 1 minute"}, headers={"Retry-After": "5"})
    responses = iter([limited, limited, httpx.Response(200, json=_run("succeeded", result={"status": "up"}))])
    run = _client(lambda req: next(responses)).checks.wait_for_check_run(42, RUN_ID)
    assert run.status == "succeeded"
    assert fake_clock["sleeps"] == [5, 5]


def test_wait_for_check_run_times_out_with_last_run(fake_clock):
    handler = lambda req: httpx.Response(200, json=_run("running"))  # noqa: E731
    with pytest.raises(CheckRunWaitTimeout) as exc:
        _client(handler).checks.wait_for_check_run(42, RUN_ID, timeout=10, poll_interval=3)
    assert exc.value.run is not None
    assert exc.value.run.status == "running"
    assert "last status: running" in str(exc.value)
    assert sum(fake_clock["sleeps"]) <= 10


def test_async_run_now_and_wait(fake_clock):
    states = iter([_run("running"), _run("succeeded", result={"status": "up"})])

    def handler(req):
        if req.method == "POST":
            return httpx.Response(200, json=_queued(locations=3))
        return httpx.Response(200, json=next(states))

    async def scenario():
        async with _async_client(handler) as sc:
            started = await sc.checks.run_check_now(42)
            return started, await sc.checks.wait_for_check_run(42, started.run_id, poll_interval=1)

    started, run = asyncio.run(scenario())
    assert started.locations == 3
    assert run.status == "succeeded"
    assert fake_clock["sleeps"] == [3]  # poll_interval=1 is raised to the 3 s floor


def test_async_run_check_now_429():
    def handler(req):
        return httpx.Response(429, json={"detail": "Try again in 30 seconds."}, headers={"Retry-After": "30"})

    async def scenario():
        async with _async_client(handler) as sc:
            await sc.checks.run_check_now(42)

    with pytest.raises(RateLimitedError) as exc:
        asyncio.run(scenario())
    assert exc.value.retry_after == 30
