#!/usr/bin/env python3
"""Generate the fluent resource facade over the openapi-python-client core.

The core (``syschecks/_sdk``) exposes one module per endpoint with functional
``sync``/``asyncio`` helpers that all take ``client=`` explicitly. That is a
solid typed foundation but not a product-grade SDK surface. This script emits a
Stripe-style facade so clients write::

    syschecks = SyschecksClient(base_url=..., token=...)
    syschecks.checks.list_checks()
    syschecks.checks.create_new_check(body=CheckCreate(...))

For every endpoint we render a REAL typed signature (copied faithfully from the
generated ``sync`` function, minus ``client``) so editors keep full autocomplete
and type-checking -- no ``*args, **kwargs`` shortcut.
"""
import enum
import importlib
import inspect
import keyword
import re
import sys
import types as pytypes
import typing
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PKG = ROOT / "syschecks"
API = PKG / "_sdk" / "api"

sys.path.insert(0, str(ROOT))

# Chicken-and-egg: importing `syschecks._sdk` below runs `syschecks/__init__.py`,
# which imports the PREVIOUS facade. If the spec changed (an endpoint dropped),
# that stale facade references a now-missing `_sdk` module and import-crashes.
# Neutralise any prior facade first so the fresh `_sdk` imports cleanly.
import shutil  # noqa: E402

shutil.rmtree(PKG / "resources", ignore_errors=True)
for _f in ("client.py", "models.py"):
    (PKG / _f).unlink(missing_ok=True)
(PKG / "__init__.py").write_text("")

# An untyped answer can be a file (CSV, PDF, Markdown): do not parse it as JSON. See _files.py.
_UNTYPED = re.compile(r"(response_\d+) = response\.json\(\)\n(\s+return \1\n)")
for _f in API.rglob("*.py"):
    _src, _found = _UNTYPED.subn(r"\1 = json_or_bytes(response)\n\2", _f.read_text())
    if _found:
        _f.write_text(_src.replace("import httpx\n", "import httpx\n\nfrom ...._files import json_or_bytes\n", 1))

from syschecks._sdk.types import Unset  # noqa: E402


def pascal(tag: str) -> str:
    return "".join(p.capitalize() for p in re.split(r"[_\-]+", tag)) or "Default"


def render_annotation(ann, imports: set) -> str:
    """Render a runtime annotation object back into valid source text,
    recording every non-builtin name that must be imported."""
    if ann is inspect.Signature.empty:
        return ""
    if ann is type(None):
        return "None"
    if ann is typing.Any:
        imports.add(("typing", "Any"))
        return "Any"

    origin = typing.get_origin(ann)
    if origin is typing.Union or origin is getattr(pytypes, "UnionType", ()):
        parts, has_none = [], False
        for arg in typing.get_args(ann):
            if arg is type(None):
                has_none = True
                continue
            parts.append(render_annotation(arg, imports))
        # de-dup while preserving order, None last (Optional-style)
        seen, uniq = set(), []
        for p in parts:
            if p not in seen:
                seen.add(p)
                uniq.append(p)
        if has_none:
            uniq.append("None")
        return " | ".join(uniq)

    if origin in (list, typing.List):
        (inner,) = typing.get_args(ann) or (typing.Any,)
        return f"list[{render_annotation(inner, imports)}]"
    if origin in (dict, typing.Dict):
        args = typing.get_args(ann) or (typing.Any, typing.Any)
        k, v = (render_annotation(a, imports) for a in args)
        return f"dict[{k}, {v}]"

    if isinstance(ann, type):
        mod, name = ann.__module__, ann.__name__
        if mod == "builtins":
            return name
        imports.add((mod, name))
        return name

    # Fallback: stringify and hope it's a bare name we can import from typing.
    return str(ann)


def render_default(default, imports: set) -> str:
    if default is inspect.Signature.empty:
        return ""
    if isinstance(default, Unset):
        imports.add(("syschecks._sdk.types", "UNSET"))
        return "UNSET"
    if isinstance(default, enum.Enum):
        cls = type(default)
        imports.add((cls.__module__, cls.__name__))
        return f"{cls.__name__}.{default.name}"
    if default is None or isinstance(default, (bool, int, float, str)):
        return repr(default)
    # Unknown sentinel/object -> safest is UNSET (never a real caller value).
    imports.add(("syschecks._sdk.types", "UNSET"))
    return "UNSET"


def build_method(op: str, fn, imports: set, call: str, is_async: bool = False) -> str:
    sig = inspect.signature(fn)
    positional, kwonly, forward = [], [], []
    for pname, p in sig.parameters.items():
        if pname == "client":
            continue
        ann = render_annotation(p.annotation, imports)
        default = render_default(p.default, imports)
        piece = pname
        if ann:
            piece += f": {ann}"
        if default:
            piece += f" = {default}"
        if p.kind == inspect.Parameter.KEYWORD_ONLY:
            kwonly.append(piece)
        else:
            positional.append(piece)
        forward.append(f"{pname}={pname}")

    ret = render_annotation(sig.return_annotation, imports)
    params = ["self"] + positional + (["*"] + kwonly if kwonly else [])
    ret_hint = f" -> {ret}" if ret else ""
    call_args = ", ".join(["client=self._client"] + forward)
    kw, await_ = ("async ", "await ") if is_async else ("", "")
    return (
        f"    {kw}def {op}(" + ", ".join(params) + f"){ret_hint}:\n"
        f"        return {await_}_{op}.{call}({call_args})\n"
    )


def gen_group(tag: str) -> tuple[str, str]:
    """Return (sync_class, async_class, source) for one resource group."""
    # endpoint modules = every .py file in the group dir (except __init__)
    op_names = sorted(
        f.stem
        for f in (API / tag).glob("*.py")
        if f.stem != "__init__"
    )
    imports: set = set()
    sync_methods, async_methods, op_imports = [], [], []
    for op in op_names:
        if op in SSE_SKIP:
            # event_stream is re-exposed below via the streaming helper, so it is
            # not really omitted; only record genuinely-dropped SSE endpoints.
            if not (tag == "events" and op == "event_stream"):
                SKIPPED.append(f"{tag}.{op} (SSE stream)")
            continue
        if (tag, op) in RUN_NOW_OPS:
            continue  # hand-written in syschecks/_run_now.py, injected below
        mod = importlib.import_module(f"syschecks._sdk.api.{tag}.{op}")
        # Prefer the typed `sync`; fall back to `sync_detailed` (Response[Any])
        # for endpoints whose backend route has no response_model yet. The
        # async variant mirrors whichever sync variant we picked.
        fn, sync_call, async_call = getattr(mod, "sync", None), "sync", "asyncio"
        if fn is None:
            fn, sync_call, async_call = (
                getattr(mod, "sync_detailed", None),
                "sync_detailed",
                "asyncio_detailed",
            )
        if fn is None:
            SKIPPED.append(f"{tag}.{op} (no sync/sync_detailed)")
            continue
        op_imports.append(f"from .._sdk.api.{tag} import {op} as _{op}")
        # signatures are identical across sync/async variants -> one sig source
        sync_methods.append(build_method(op, fn, imports, sync_call, is_async=False))
        async_methods.append(build_method(op, fn, imports, async_call, is_async=True))

    # Hand-written SSE streaming (the /api/events stream can't be a buffered
    # request). Injected as a real method on the events resource.
    stream_import = ""
    if tag == "events":
        stream_import = (
            "from .._streaming import astream_events as _astream_events, "
            "stream_events as _stream_events\n"
        )
        sync_methods.append(
            "    def event_stream(self, *, timeout=None):\n"
            '        """Stream events from /api/events as they arrive (SSE)."""\n'
            "        return _stream_events(self._client, timeout=timeout)\n"
        )
        async_methods.append(
            "    def event_stream(self, *, timeout=None):\n"
            '        """Stream events from /api/events as they arrive (SSE)."""\n'
            "        return _astream_events(self._client, timeout=timeout)\n"
        )

    # Hand-written Run Now (a 429 must raise RateLimitedError with Retry-After;
    # the generated code returns None or drops the header) plus the poll helper.
    if tag == "checks":
        stream_import += RUN_NOW_IMPORT
        imports.add(("syschecks._sdk.models.check_run_now_response", "CheckRunNowResponse"))
        imports.add(("syschecks._sdk.models.check_run_response", "CheckRunResponse"))
        imports.add(("syschecks._sdk.models.http_validation_error", "HTTPValidationError"))
        sync_methods.extend(_split_methods(RUN_NOW_SYNC))
        async_methods.extend(_split_methods(RUN_NOW_ASYNC))
        sync_methods.sort(key=_method_name)
        async_methods.sort(key=_method_name)

    cls = pascal(tag)
    acls = f"Async{cls}"
    import_lines = "\n".join(
        f"from {m} import {n}" for m, n in sorted(imports)
    )
    header = (
        '"""Auto-generated resource facade. Do not edit by hand."""\n'
        "from __future__ import annotations\n\n"
        + import_lines + ("\n" if import_lines else "")
        + "\n".join(op_imports) + "\n"
        + stream_import + "\n\n"
    )
    sync_body = (
        f"class {cls}:\n"
        f"    def __init__(self, client) -> None:\n"
        f"        self._client = client\n\n"
        + "\n".join(sync_methods)
    )
    async_body = (
        f"class {acls}:\n"
        f"    def __init__(self, client) -> None:\n"
        f"        self._client = client\n\n"
        + "\n".join(async_methods)
    )
    return cls, acls, header + sync_body + "\n\n" + async_body


RUN_NOW_OPS = {("checks", "run_check_now"), ("checks", "get_check_run")}
RUN_NOW_IMPORT = (
    "from .. import _run_now\n"
    "from .._run_now import DEFAULT_POLL_INTERVAL, DEFAULT_WAIT_TIMEOUT\n"
)
RUN_NOW_SYNC = """\
    def get_check_run(self, check_id: int, run_id: str) -> CheckRunResponse | HTTPValidationError | None:
        \"\"\"Read a Run Now run. Raises RateLimitedError (retry_after) on 429.\"\"\"
        return _run_now.get_check_run(self._client, check_id, run_id)

    def run_check_now(self, check_id: int) -> CheckRunNowResponse | HTTPValidationError | None:
        \"\"\"Queue an immediate run. Raises RateLimitedError (retry_after) on 429.\"\"\"
        return _run_now.run_check_now(self._client, check_id)

    def wait_for_check_run(self, check_id: int, run_id: str, *, timeout: float = DEFAULT_WAIT_TIMEOUT, poll_interval: float = DEFAULT_POLL_INTERVAL) -> CheckRunResponse:
        \"\"\"Poll a run (every poll_interval s, at least 3) until terminal; CheckRunWaitTimeout after `timeout` s.\"\"\"
        return _run_now.wait_for_check_run(self._client, check_id, run_id, timeout=timeout, poll_interval=poll_interval)
"""
RUN_NOW_ASYNC = """\
    async def get_check_run(self, check_id: int, run_id: str) -> CheckRunResponse | HTTPValidationError | None:
        \"\"\"Read a Run Now run. Raises RateLimitedError (retry_after) on 429.\"\"\"
        return await _run_now.aget_check_run(self._client, check_id, run_id)

    async def run_check_now(self, check_id: int) -> CheckRunNowResponse | HTTPValidationError | None:
        \"\"\"Queue an immediate run. Raises RateLimitedError (retry_after) on 429.\"\"\"
        return await _run_now.arun_check_now(self._client, check_id)

    async def wait_for_check_run(self, check_id: int, run_id: str, *, timeout: float = DEFAULT_WAIT_TIMEOUT, poll_interval: float = DEFAULT_POLL_INTERVAL) -> CheckRunResponse:
        \"\"\"Poll a run (every poll_interval s, at least 3) until terminal; CheckRunWaitTimeout after `timeout` s.\"\"\"
        return await _run_now.await_for_check_run(self._client, check_id, run_id, timeout=timeout, poll_interval=poll_interval)
"""


def _split_methods(src: str) -> list:
    return [m if m.endswith("\n") else m + "\n" for m in re.split(r"\n\n(?=    (?:async )?def )", src)]


def _method_name(src: str) -> str:
    return re.search(r"def (\w+)\(", src).group(1)


SKIP_GROUPS = {"__pycache__", "default"}  # default = API root only, not a resource
SSE_SKIP = {"event_stream", "sse_metrics", "sse_stats"}  # streaming, not v1 SDK
SKIPPED: list = []  # audit trail of intentionally-omitted endpoints


def main() -> None:
    tags = sorted(
        d.name
        for d in API.iterdir()
        if d.is_dir() and d.name not in SKIP_GROUPS and (d / "__init__.py").exists()
    )
    resources_dir = PKG / "resources"
    resources_dir.mkdir(exist_ok=True)
    (resources_dir / "__init__.py").write_text("")

    registry = []  # (tag, sync_class, async_class)
    for tag in tags:
        cls, acls, src = gen_group(tag)
        (resources_dir / f"{tag}.py").write_text(src)
        registry.append((tag, cls, acls))

    # client.py -- the fluent roots (sync + async)
    client_imports = "\n".join(
        f"from .resources.{tag} import {cls}, {acls}" for tag, cls, acls in registry
    )
    sync_attrs = "\n".join(
        f"        self.{tag} = {cls}(self._client)" for tag, cls, _ in registry
    )
    async_attrs = "\n".join(
        f"        self.{tag} = {acls}(self._client)" for tag, _, acls in registry
    )
    client_src = f'''"""Auto-generated. Do not edit by hand."""
from __future__ import annotations

from ._sdk.client import AuthenticatedClient
{client_imports}


class SyschecksClient:
    """Fluent, typed client for the Syschecks API.

    Example::

        sc = SyschecksClient(base_url="https://syschecks.com", token="pat_...")
        sc.checks.list_checks()

    On an unexpected HTTP status the underlying call raises ``SyschecksError``.
    Pass ``raise_on_unexpected_status=False`` to opt out, or ``timeout=`` /
    ``httpx_args=`` to tune the transport.
    """

    def __init__(
        self,
        *,
        base_url: str,
        token: str,
        raise_on_unexpected_status: bool = True,
        **kwargs,
    ) -> None:
        self._client = AuthenticatedClient(
            base_url=base_url,
            token=token,
            raise_on_unexpected_status=raise_on_unexpected_status,
            **kwargs,
        )
{sync_attrs}


class AsyncSyschecksClient:
    """Async counterpart of :class:`SyschecksClient` -- every method is awaitable.

    Example::

        async with AsyncSyschecksClient(base_url="https://syschecks.com", token="pat_...") as sc:
            await sc.checks.list_checks()
    """

    def __init__(
        self,
        *,
        base_url: str,
        token: str,
        raise_on_unexpected_status: bool = True,
        **kwargs,
    ) -> None:
        self._client = AuthenticatedClient(
            base_url=base_url,
            token=token,
            raise_on_unexpected_status=raise_on_unexpected_status,
            **kwargs,
        )
{async_attrs}

    async def __aenter__(self) -> "AsyncSyschecksClient":
        await self._client.__aenter__()
        return self

    async def __aexit__(self, *exc) -> None:
        await self._client.__aexit__(*exc)
'''
    (PKG / "client.py").write_text(client_src)

    init_src = '''"""Syschecks -- official Python SDK for the Syschecks API."""
from importlib.metadata import PackageNotFoundError
from importlib.metadata import version as _version

from ._sdk.errors import UnexpectedStatus as SyschecksError
from ._run_now import CheckRunWaitTimeout, RateLimitedError
from ._sdk.types import UNSET, Response, Unset
from .client import AsyncSyschecksClient, SyschecksClient

try:
    __version__ = _version("syschecks")
except PackageNotFoundError:  # pragma: no cover - source checkout
    __version__ = "0.0.0"

__all__ = [
    "SyschecksClient",
    "AsyncSyschecksClient",
    "SyschecksError",
    "RateLimitedError",
    "CheckRunWaitTimeout",
    "Response",
    "UNSET",
    "Unset",
    "__version__",
]
'''
    (PKG / "__init__.py").write_text(init_src)

    # Clean public model surface: `from syschecks.models import CheckCreate`
    # instead of reaching into the private `_sdk`.
    models_src = '''"""Public request/response models for the Syschecks SDK."""
from ._sdk.models import *  # noqa: F401,F403
from ._sdk.models import MaintenanceWindowOut
from ._sdk.models import __all__ as _sdk_all

# Deprecated alias kept for source compatibility after the backend renamed
# MaintenanceWindowResponse to MaintenanceWindowOut.
MaintenanceWindowResponse = MaintenanceWindowOut

__all__ = [*_sdk_all, "MaintenanceWindowResponse"]
'''
    (PKG / "models.py").write_text(models_src)

    # PEP 561 marker so consumers' type checkers see our annotations.
    (PKG / "py.typed").write_text("")

    print(f"facade: {len(registry)} resource groups (sync + async)")
    for tag, cls, acls in registry:
        print(f"  {tag:24} -> sc.{tag} ({cls} / {acls})")
    if SKIPPED:
        print(f"\nintentionally omitted ({len(SKIPPED)}):")
        for s in SKIPPED:
            print(f"  - {s}")


if __name__ == "__main__":
    main()
