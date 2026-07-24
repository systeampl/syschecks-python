"""Auto-generated resource facade. Do not edit by hand."""
from __future__ import annotations

from datetime import datetime
from syschecks._sdk.models.create_change_event_body import CreateChangeEventBody
from syschecks._sdk.models.http_validation_error import HTTPValidationError
from syschecks._sdk.types import UNSET
from syschecks._sdk.types import Unset
from typing import Any
from .._sdk.api.change_events import correlate_change_events as _correlate_change_events
from .._sdk.api.change_events import create_change_event as _create_change_event
from .._sdk.api.change_events import delete_change_event as _delete_change_event
from .._sdk.api.change_events import list_change_events as _list_change_events


class ChangeEvents:
    def __init__(self, client) -> None:
        self._client = client

    def correlate_change_events(self, org_id: int, incident_id: int) -> Any | HTTPValidationError | None:
        return _correlate_change_events.sync(client=self._client, org_id=org_id, incident_id=incident_id)

    def create_change_event(self, *, body: CreateChangeEventBody) -> Any | HTTPValidationError | None:
        return _create_change_event.sync(client=self._client, body=body)

    def delete_change_event(self, org_id: int, event_id: int) -> Any | HTTPValidationError | None:
        return _delete_change_event.sync(client=self._client, org_id=org_id, event_id=event_id)

    def list_change_events(self, org_id: int, *, event_type: str | Unset | None = UNSET, service_name: str | Unset | None = UNSET, from_date: datetime | Unset | None = UNSET, to_date: datetime | Unset | None = UNSET, page: int | Unset = 1, per_page: int | Unset = 50) -> Any | HTTPValidationError | None:
        return _list_change_events.sync(client=self._client, org_id=org_id, event_type=event_type, service_name=service_name, from_date=from_date, to_date=to_date, page=page, per_page=per_page)


class AsyncChangeEvents:
    def __init__(self, client) -> None:
        self._client = client

    async def correlate_change_events(self, org_id: int, incident_id: int) -> Any | HTTPValidationError | None:
        return await _correlate_change_events.asyncio(client=self._client, org_id=org_id, incident_id=incident_id)

    async def create_change_event(self, *, body: CreateChangeEventBody) -> Any | HTTPValidationError | None:
        return await _create_change_event.asyncio(client=self._client, body=body)

    async def delete_change_event(self, org_id: int, event_id: int) -> Any | HTTPValidationError | None:
        return await _delete_change_event.asyncio(client=self._client, org_id=org_id, event_id=event_id)

    async def list_change_events(self, org_id: int, *, event_type: str | Unset | None = UNSET, service_name: str | Unset | None = UNSET, from_date: datetime | Unset | None = UNSET, to_date: datetime | Unset | None = UNSET, page: int | Unset = 1, per_page: int | Unset = 50) -> Any | HTTPValidationError | None:
        return await _list_change_events.asyncio(client=self._client, org_id=org_id, event_type=event_type, service_name=service_name, from_date=from_date, to_date=to_date, page=page, per_page=per_page)
