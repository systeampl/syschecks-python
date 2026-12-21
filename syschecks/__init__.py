"""Syschecks -- official Python SDK for the Syschecks API."""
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
