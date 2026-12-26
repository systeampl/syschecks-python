"""File downloads (CSV, PDF, Markdown, attachments) in the generated core. Hand-written.

The API documents these endpoints without a content type of their own, so the generated code
would parse every answer as JSON. ``scripts/gen_facade.py`` puts this function in its place.
"""
from __future__ import annotations

from typing import Any

import httpx


def json_or_bytes(response: httpx.Response) -> Any:
    """The parsed JSON body, or the raw ``bytes`` when the server sent a file."""
    content_type = response.headers.get("content-type", "application/json")
    return response.json() if "json" in content_type.lower() else response.content
