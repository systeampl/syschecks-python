"""Server-Sent Events (SSE) support for the `/api/events` stream.

Hand-written, not generated: openapi-python-client models the events endpoint as
a normal request that buffers the whole body, which never returns for an open
stream. These helpers stream the connection and yield each event as it arrives.

An event is the JSON-decoded payload of an SSE ``data:`` frame (falling back to
the raw string if it is not JSON). Comment/heartbeat lines (`:` ...) and the
`event:`/`id:`/`retry:` fields are ignored for this minimal client.
"""
from __future__ import annotations

import json
from typing import Any, AsyncIterator, Iterator

_PATH = "/api/events"


def _decode(payload: str) -> Any:
    try:
        return json.loads(payload)
    except (ValueError, TypeError):
        return payload


def stream_events(client, *, timeout: Any = None) -> Iterator[Any]:
    """Yield events from the SSE stream synchronously.

    Example::

        for event in sc.events.event_stream():
            print(event)
    """
    httpx_client = client.get_httpx_client()
    with httpx_client.stream("GET", _PATH, timeout=timeout) as response:
        response.raise_for_status()
        data: list[str] = []
        for line in response.iter_lines():
            if line == "":
                if data:
                    yield _decode("\n".join(data))
                    data = []
                continue
            if line.startswith(":"):
                continue
            if line.startswith("data:"):
                data.append(line[5:].lstrip())


async def astream_events(client, *, timeout: Any = None) -> AsyncIterator[Any]:
    """Yield events from the SSE stream asynchronously.

    Example::

        async for event in sc.events.event_stream():
            print(event)
    """
    httpx_client = client.get_async_httpx_client()
    async with httpx_client.stream("GET", _PATH, timeout=timeout) as response:
        response.raise_for_status()
        data: list[str] = []
        async for line in response.aiter_lines():
            if line == "":
                if data:
                    yield _decode("\n".join(data))
                    data = []
                continue
            if line.startswith(":"):
                continue
            if line.startswith("data:"):
                data.append(line[5:].lstrip())
