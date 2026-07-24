"""Auto-generated resource facade. Do not edit by hand."""
from __future__ import annotations

from syschecks._sdk.models.http_validation_error import HTTPValidationError
from syschecks._sdk.models.metrics_key_create import MetricsKeyCreate
from syschecks._sdk.models.metrics_key_created_response import MetricsKeyCreatedResponse
from syschecks._sdk.models.metrics_key_response import MetricsKeyResponse
from syschecks._sdk.types import Unset
from typing import Any
from .._sdk.api.metrics import create_metrics_key as _create_metrics_key
from .._sdk.api.metrics import deactivate_metrics_key as _deactivate_metrics_key
from .._sdk.api.metrics import get_metrics_by_key as _get_metrics_by_key
from .._sdk.api.metrics import list_metrics_keys as _list_metrics_keys
from .._sdk.api.metrics import rotate_metrics_key as _rotate_metrics_key


class Metrics:
    def __init__(self, client) -> None:
        self._client = client

    def create_metrics_key(self, project_id: int, *, body: MetricsKeyCreate) -> HTTPValidationError | MetricsKeyCreatedResponse | None:
        return _create_metrics_key.sync(client=self._client, project_id=project_id, body=body)

    def deactivate_metrics_key(self, project_id: int, key_id: int) -> Any | HTTPValidationError | None:
        return _deactivate_metrics_key.sync(client=self._client, project_id=project_id, key_id=key_id)

    def get_metrics_by_key(self, metrics_key: str, *, format_: str | Unset = 'prometheus') -> Any | HTTPValidationError | None:
        return _get_metrics_by_key.sync(client=self._client, metrics_key=metrics_key, format_=format_)

    def list_metrics_keys(self, project_id: int) -> HTTPValidationError | list[MetricsKeyResponse] | None:
        return _list_metrics_keys.sync(client=self._client, project_id=project_id)

    def rotate_metrics_key(self, project_id: int, key_id: int) -> HTTPValidationError | MetricsKeyCreatedResponse | None:
        return _rotate_metrics_key.sync(client=self._client, project_id=project_id, key_id=key_id)


class AsyncMetrics:
    def __init__(self, client) -> None:
        self._client = client

    async def create_metrics_key(self, project_id: int, *, body: MetricsKeyCreate) -> HTTPValidationError | MetricsKeyCreatedResponse | None:
        return await _create_metrics_key.asyncio(client=self._client, project_id=project_id, body=body)

    async def deactivate_metrics_key(self, project_id: int, key_id: int) -> Any | HTTPValidationError | None:
        return await _deactivate_metrics_key.asyncio(client=self._client, project_id=project_id, key_id=key_id)

    async def get_metrics_by_key(self, metrics_key: str, *, format_: str | Unset = 'prometheus') -> Any | HTTPValidationError | None:
        return await _get_metrics_by_key.asyncio(client=self._client, metrics_key=metrics_key, format_=format_)

    async def list_metrics_keys(self, project_id: int) -> HTTPValidationError | list[MetricsKeyResponse] | None:
        return await _list_metrics_keys.asyncio(client=self._client, project_id=project_id)

    async def rotate_metrics_key(self, project_id: int, key_id: int) -> HTTPValidationError | MetricsKeyCreatedResponse | None:
        return await _rotate_metrics_key.asyncio(client=self._client, project_id=project_id, key_id=key_id)
