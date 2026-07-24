"""Auto-generated resource facade. Do not edit by hand."""
from __future__ import annotations

from syschecks._sdk.models.http_validation_error import HTTPValidationError
from syschecks._sdk.models.maintenance_window_create import MaintenanceWindowCreate
from syschecks._sdk.models.maintenance_window_response import MaintenanceWindowResponse
from syschecks._sdk.models.maintenance_window_update import MaintenanceWindowUpdate
from syschecks._sdk.types import UNSET
from syschecks._sdk.types import Unset
from typing import Any
from .._sdk.api.maintenance import check_maintenance_status as _check_maintenance_status
from .._sdk.api.maintenance import create_maintenance_window as _create_maintenance_window
from .._sdk.api.maintenance import delete_maintenance_window as _delete_maintenance_window
from .._sdk.api.maintenance import get_maintenance_window as _get_maintenance_window
from .._sdk.api.maintenance import list_active_maintenance_windows as _list_active_maintenance_windows
from .._sdk.api.maintenance import list_maintenance_windows as _list_maintenance_windows
from .._sdk.api.maintenance import update_maintenance_window as _update_maintenance_window


class Maintenance:
    def __init__(self, client) -> None:
        self._client = client

    def check_maintenance_status(self, check_id: int) -> Any | HTTPValidationError | None:
        return _check_maintenance_status.sync(client=self._client, check_id=check_id)

    def create_maintenance_window(self, *, body: MaintenanceWindowCreate) -> HTTPValidationError | MaintenanceWindowResponse | None:
        return _create_maintenance_window.sync(client=self._client, body=body)

    def delete_maintenance_window(self, window_id: int) -> Any | HTTPValidationError | None:
        return _delete_maintenance_window.sync(client=self._client, window_id=window_id)

    def get_maintenance_window(self, window_id: int) -> HTTPValidationError | MaintenanceWindowResponse | None:
        return _get_maintenance_window.sync(client=self._client, window_id=window_id)

    def list_active_maintenance_windows(self) -> list[MaintenanceWindowResponse] | None:
        return _list_active_maintenance_windows.sync(client=self._client)

    def list_maintenance_windows(self, *, active_only: bool | Unset = False, organization_id: int | Unset | None = UNSET) -> HTTPValidationError | list[MaintenanceWindowResponse] | None:
        return _list_maintenance_windows.sync(client=self._client, active_only=active_only, organization_id=organization_id)

    def update_maintenance_window(self, window_id: int, *, body: MaintenanceWindowUpdate) -> HTTPValidationError | MaintenanceWindowResponse | None:
        return _update_maintenance_window.sync(client=self._client, window_id=window_id, body=body)


class AsyncMaintenance:
    def __init__(self, client) -> None:
        self._client = client

    async def check_maintenance_status(self, check_id: int) -> Any | HTTPValidationError | None:
        return await _check_maintenance_status.asyncio(client=self._client, check_id=check_id)

    async def create_maintenance_window(self, *, body: MaintenanceWindowCreate) -> HTTPValidationError | MaintenanceWindowResponse | None:
        return await _create_maintenance_window.asyncio(client=self._client, body=body)

    async def delete_maintenance_window(self, window_id: int) -> Any | HTTPValidationError | None:
        return await _delete_maintenance_window.asyncio(client=self._client, window_id=window_id)

    async def get_maintenance_window(self, window_id: int) -> HTTPValidationError | MaintenanceWindowResponse | None:
        return await _get_maintenance_window.asyncio(client=self._client, window_id=window_id)

    async def list_active_maintenance_windows(self) -> list[MaintenanceWindowResponse] | None:
        return await _list_active_maintenance_windows.asyncio(client=self._client)

    async def list_maintenance_windows(self, *, active_only: bool | Unset = False, organization_id: int | Unset | None = UNSET) -> HTTPValidationError | list[MaintenanceWindowResponse] | None:
        return await _list_maintenance_windows.asyncio(client=self._client, active_only=active_only, organization_id=organization_id)

    async def update_maintenance_window(self, window_id: int, *, body: MaintenanceWindowUpdate) -> HTTPValidationError | MaintenanceWindowResponse | None:
        return await _update_maintenance_window.asyncio(client=self._client, window_id=window_id, body=body)
