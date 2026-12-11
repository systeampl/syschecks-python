"""Auto-generated resource facade. Do not edit by hand."""
from __future__ import annotations

from syschecks._sdk.models.http_validation_error import HTTPValidationError
from syschecks._sdk.models.lifecycle_catalogue_item import LifecycleCatalogueItem
from syschecks._sdk.models.lifecycle_event_item import LifecycleEventItem
from syschecks._sdk.models.lifecycle_watch_response import LifecycleWatchResponse
from syschecks._sdk.models.lifecycle_watch_upsert import LifecycleWatchUpsert
from typing import Any
from .._sdk.api.lifecycle import delete_lifecycle_watch as _delete_lifecycle_watch
from .._sdk.api.lifecycle import get_lifecycle_catalogue as _get_lifecycle_catalogue
from .._sdk.api.lifecycle import get_lifecycle_watch as _get_lifecycle_watch
from .._sdk.api.lifecycle import list_lifecycle_events as _list_lifecycle_events
from .._sdk.api.lifecycle import list_lifecycle_sources as _list_lifecycle_sources
from .._sdk.api.lifecycle import list_lifecycle_watches as _list_lifecycle_watches
from .._sdk.api.lifecycle import upsert_lifecycle_watch as _upsert_lifecycle_watch


class Lifecycle:
    def __init__(self, client) -> None:
        self._client = client

    def delete_lifecycle_watch(self, org_id: int, watch_id: int) -> Any | HTTPValidationError | None:
        return _delete_lifecycle_watch.sync(client=self._client, org_id=org_id, watch_id=watch_id)

    def get_lifecycle_catalogue(self) -> list[LifecycleCatalogueItem] | None:
        return _get_lifecycle_catalogue.sync(client=self._client)

    def get_lifecycle_watch(self, org_id: int, watch_id: int) -> HTTPValidationError | LifecycleWatchResponse | None:
        return _get_lifecycle_watch.sync(client=self._client, org_id=org_id, watch_id=watch_id)

    def list_lifecycle_events(self) -> list[LifecycleEventItem] | None:
        return _list_lifecycle_events.sync(client=self._client)

    def list_lifecycle_sources(self) -> syschecks._sdk.types.Response[typing.Any]:
        return _list_lifecycle_sources.sync_detailed(client=self._client)

    def list_lifecycle_watches(self, org_id: int) -> HTTPValidationError | list[LifecycleWatchResponse] | None:
        return _list_lifecycle_watches.sync(client=self._client, org_id=org_id)

    def upsert_lifecycle_watch(self, org_id: int, *, body: LifecycleWatchUpsert) -> Any | HTTPValidationError | None:
        return _upsert_lifecycle_watch.sync(client=self._client, org_id=org_id, body=body)


class AsyncLifecycle:
    def __init__(self, client) -> None:
        self._client = client

    async def delete_lifecycle_watch(self, org_id: int, watch_id: int) -> Any | HTTPValidationError | None:
        return await _delete_lifecycle_watch.asyncio(client=self._client, org_id=org_id, watch_id=watch_id)

    async def get_lifecycle_catalogue(self) -> list[LifecycleCatalogueItem] | None:
        return await _get_lifecycle_catalogue.asyncio(client=self._client)

    async def get_lifecycle_watch(self, org_id: int, watch_id: int) -> HTTPValidationError | LifecycleWatchResponse | None:
        return await _get_lifecycle_watch.asyncio(client=self._client, org_id=org_id, watch_id=watch_id)

    async def list_lifecycle_events(self) -> list[LifecycleEventItem] | None:
        return await _list_lifecycle_events.asyncio(client=self._client)

    async def list_lifecycle_sources(self) -> syschecks._sdk.types.Response[typing.Any]:
        return await _list_lifecycle_sources.asyncio_detailed(client=self._client)

    async def list_lifecycle_watches(self, org_id: int) -> HTTPValidationError | list[LifecycleWatchResponse] | None:
        return await _list_lifecycle_watches.asyncio(client=self._client, org_id=org_id)

    async def upsert_lifecycle_watch(self, org_id: int, *, body: LifecycleWatchUpsert) -> Any | HTTPValidationError | None:
        return await _upsert_lifecycle_watch.asyncio(client=self._client, org_id=org_id, body=body)
