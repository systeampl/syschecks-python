"""Auto-generated resource facade. Do not edit by hand."""
from __future__ import annotations

from syschecks._sdk.models.categorize_request import CategorizeRequest
from syschecks._sdk.models.http_validation_error import HTTPValidationError
from syschecks._sdk.types import Unset
from typing import Any
from .._sdk.api.incident_analytics import categorize_incident as _categorize_incident
from .._sdk.api.incident_analytics import get_incident_analytics as _get_incident_analytics
from .._sdk.api.incident_analytics import get_incident_tags as _get_incident_tags


class IncidentAnalytics:
    def __init__(self, client) -> None:
        self._client = client

    def categorize_incident(self, org_id: int, incident_id: int, *, body: CategorizeRequest) -> Any | HTTPValidationError | None:
        return _categorize_incident.sync(client=self._client, org_id=org_id, incident_id=incident_id, body=body)

    def get_incident_analytics(self, org_id: int, *, period: str | Unset = '30d') -> Any | HTTPValidationError | None:
        return _get_incident_analytics.sync(client=self._client, org_id=org_id, period=period)

    def get_incident_tags(self, org_id: int) -> Any | HTTPValidationError | None:
        return _get_incident_tags.sync(client=self._client, org_id=org_id)


class AsyncIncidentAnalytics:
    def __init__(self, client) -> None:
        self._client = client

    async def categorize_incident(self, org_id: int, incident_id: int, *, body: CategorizeRequest) -> Any | HTTPValidationError | None:
        return await _categorize_incident.asyncio(client=self._client, org_id=org_id, incident_id=incident_id, body=body)

    async def get_incident_analytics(self, org_id: int, *, period: str | Unset = '30d') -> Any | HTTPValidationError | None:
        return await _get_incident_analytics.asyncio(client=self._client, org_id=org_id, period=period)

    async def get_incident_tags(self, org_id: int) -> Any | HTTPValidationError | None:
        return await _get_incident_tags.asyncio(client=self._client, org_id=org_id)
