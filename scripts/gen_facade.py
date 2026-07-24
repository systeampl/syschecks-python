#!/usr/bin/env python3
"""Generate the fluent resource facade over the openapi-python-client core.

The core (``syschecks/_sdk``) exposes one module per endpoint with functional
``sync``/``asyncio`` helpers that all take ``client=`` explicitly. That is a
solid typed foundation but not a product-grade SDK surface. This script emits a
Stripe/Anthropic-style facade so clients write::

    syschecks = SyschecksClient(base_url=..., token=...)
    syschecks.checks.list_checks()
    syschecks.checks.create_new_check(body=CheckCreate(...))

For every endpoint we render a REAL typed signature (copied faithfully from the
generated ``sync`` function, minus ``client``) so editors keep full autocomplete
and type-checking -- no ``*args, **kwargs`` shortcut.
"""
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
    if default is None or isinstance(default, (bool, int, float, str)):
        return repr(default)
    # Unknown sentinel/object -> safest is UNSET (never a real caller value).
    imports.add(("syschecks._sdk.types", "UNSET"))
    return "UNSET"


def build_method(op: str, fn, imports: set, call: str) -> str:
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
    body_ret = f"        return _{op}.{call}({call_args})"
    return (
        f"    def {op}(" + ", ".join(params) + f"){ret_hint}:\n"
        f"{body_ret}\n"
    )


def gen_group(tag: str) -> tuple[str, str]:
    """Return (class_name, source) for one resource group."""
    grp_mod = importlib.import_module(f"syschecks._sdk.api.{tag}")
    # endpoint modules = every .py file in the group dir (except __init__)
    op_names = sorted(
        f.stem
        for f in (API / tag).glob("*.py")
        if f.stem != "__init__"
    )
    imports: set = set()
    methods, op_imports = [], []
    for op in op_names:
        if op in SSE_SKIP:
            SKIPPED.append(f"{tag}.{op} (SSE stream)")
            continue
        mod = importlib.import_module(f"syschecks._sdk.api.{tag}.{op}")
        # Prefer the typed `sync`; fall back to `sync_detailed` (Response[Any])
        # for endpoints whose backend route has no response_model yet.
        fn, call = getattr(mod, "sync", None), "sync"
        if fn is None:
            fn, call = getattr(mod, "sync_detailed", None), "sync_detailed"
        if fn is None:
            SKIPPED.append(f"{tag}.{op} (no sync/sync_detailed)")
            continue
        op_imports.append(f"from .._sdk.api.{tag} import {op} as _{op}")
        methods.append(build_method(op, fn, imports, call))

    cls = pascal(tag)
    import_lines = "\n".join(
        f"from {m} import {n}" for m, n in sorted(imports)
    )
    header = (
        '"""Auto-generated resource facade. Do not edit by hand."""\n'
        "from __future__ import annotations\n\n"
        + import_lines + ("\n" if import_lines else "")
        + "\n".join(op_imports) + "\n\n\n"
    )
    body = (
        f"class {cls}:\n"
        f"    def __init__(self, client) -> None:\n"
        f"        self._client = client\n\n"
        + "\n".join(methods)
    )
    return cls, header + body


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

    registry = []  # (tag, class_name)
    for tag in tags:
        cls, src = gen_group(tag)
        (resources_dir / f"{tag}.py").write_text(src)
        registry.append((tag, cls))

    # client.py -- the fluent root
    client_imports = "\n".join(
        f"from .resources.{tag} import {cls}" for tag, cls in registry
    )
    attrs = "\n".join(
        f"        self.{tag} = {cls}(self._client)" for tag, cls in registry
    )
    client_src = f'''"""Auto-generated. Do not edit by hand."""
from __future__ import annotations

from ._sdk.client import AuthenticatedClient
{client_imports}


class SyschecksClient:
    """Fluent client for the Syschecks API.

    Example::

        sc = SyschecksClient(base_url="https://api.syschecks.com", token="...")
        sc.checks.list_checks()
    """

    def __init__(self, *, base_url: str, token: str, **kwargs) -> None:
        self._client = AuthenticatedClient(base_url=base_url, token=token, **kwargs)
{attrs}
'''
    (PKG / "client.py").write_text(client_src)

    init_src = '''"""Syschecks Python SDK."""
from .client import SyschecksClient

__all__ = ["SyschecksClient"]
'''
    (PKG / "__init__.py").write_text(init_src)

    # PEP 561 marker so consumers' type checkers see our annotations.
    (PKG / "py.typed").write_text("")

    print(f"facade: {len(registry)} resource groups")
    for tag, cls in registry:
        print(f"  {tag:24} -> sc.{tag} ({cls})")
    if SKIPPED:
        print(f"\nintentionally omitted ({len(SKIPPED)}):")
        for s in SKIPPED:
            print(f"  - {s}")


if __name__ == "__main__":
    main()
