"""Auto-generated resource facade. Do not edit by hand."""
from __future__ import annotations


from .._streaming import astream_events as _astream_events, stream_events as _stream_events


class Events:
    def __init__(self, client) -> None:
        self._client = client

    def event_stream(self, *, timeout=None):
        """Stream events from /api/events as they arrive (SSE)."""
        return _stream_events(self._client, timeout=timeout)


class AsyncEvents:
    def __init__(self, client) -> None:
        self._client = client

    def event_stream(self, *, timeout=None):
        """Stream events from /api/events as they arrive (SSE)."""
        return _astream_events(self._client, timeout=timeout)
