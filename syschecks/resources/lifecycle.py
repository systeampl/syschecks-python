"""Auto-generated resource facade. Do not edit by hand."""
from __future__ import annotations

from syschecks._sdk.models.http_validation_error import HTTPValidationError
from syschecks._sdk.models.lifecycle_watch_upsert import LifecycleWatchUpsert
from typing import Any
from .._sdk.api.lifecycle import delete_lifecycle_watch as _delete_lifecycle_watch
from .._sdk.api.lifecycle import get_lifecycle_catalogue as _get_lifecycle_catalogue
from .._sdk.api.lifecycle import get_lifecycle_watch as _get_lifecycle_watch
from .._sdk.api.lifecycle import list_lifecycle_events as _list_lifecycle_events
from .._sdk.api.lifecycle import list_lifecycle_watches as _list_lifecycle_watches
from .._sdk.api.lifecycle import upsert_lifecycle_watch as _upsert_lifecycle_watch


class Lifecycle:
    def __init__(self, client) -> None:
        self._client = client

    def delete_lifecycle_watch(self, org_id: int, watch_id: int) -> Any | HTTPValidationError | None:
        return _delete_lifecycle_watch.sync(client=self._client, org_id=org_id, watch_id=watch_id)

    def get_lifecycle_catalogue(self) -> syschecks._sdk.types.Response[typing.Any]:
        return _get_lifecycle_catalogue.sync_detailed(client=self._client)

    def get_lifecycle_watch(self, org_id: int, watch_id: int) -> Any | HTTPValidationError | None:
        return _get_lifecycle_watch.sync(client=self._client, org_id=org_id, watch_id=watch_id)

    def list_lifecycle_events(self) -> syschecks._sdk.types.Response[typing.Any]:
        return _list_lifecycle_events.sync_detailed(client=self._client)

    def list_lifecycle_watches(self, org_id: int) -> Any | HTTPValidationError | None:
        return _list_lifecycle_watches.sync(client=self._client, org_id=org_id)

    def upsert_lifecycle_watch(self, org_id: int, *, body: LifecycleWatchUpsert) -> Any | HTTPValidationError | None:
        return _upsert_lifecycle_watch.sync(client=self._client, org_id=org_id, body=body)
