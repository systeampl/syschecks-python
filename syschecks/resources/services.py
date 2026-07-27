"""Auto-generated resource facade. Do not edit by hand."""
from __future__ import annotations

from syschecks._sdk.models.dependency_create import DependencyCreate
from syschecks._sdk.models.http_validation_error import HTTPValidationError
from syschecks._sdk.models.service_create import ServiceCreate
from syschecks._sdk.models.service_detail_response import ServiceDetailResponse
from syschecks._sdk.models.service_list_item_response import ServiceListItemResponse
from syschecks._sdk.models.service_response import ServiceResponse
from syschecks._sdk.models.service_update import ServiceUpdate
from typing import Any
from .._sdk.api.services import add_dependency as _add_dependency
from .._sdk.api.services import create_service as _create_service
from .._sdk.api.services import delete_service as _delete_service
from .._sdk.api.services import get_service as _get_service
from .._sdk.api.services import list_services as _list_services
from .._sdk.api.services import remove_dependency as _remove_dependency
from .._sdk.api.services import update_service as _update_service


class Services:
    def __init__(self, client) -> None:
        self._client = client

    def add_dependency(self, org_id: int, service_id: int, *, body: DependencyCreate) -> Any | HTTPValidationError | None:
        return _add_dependency.sync(client=self._client, org_id=org_id, service_id=service_id, body=body)

    def create_service(self, org_id: int, *, body: ServiceCreate) -> HTTPValidationError | ServiceResponse | None:
        return _create_service.sync(client=self._client, org_id=org_id, body=body)

    def delete_service(self, org_id: int, service_id: int) -> Any | HTTPValidationError | None:
        return _delete_service.sync(client=self._client, org_id=org_id, service_id=service_id)

    def get_service(self, org_id: int, service_id: int) -> HTTPValidationError | ServiceDetailResponse | None:
        return _get_service.sync(client=self._client, org_id=org_id, service_id=service_id)

    def list_services(self, org_id: int) -> HTTPValidationError | list[ServiceListItemResponse] | None:
        return _list_services.sync(client=self._client, org_id=org_id)

    def remove_dependency(self, org_id: int, service_id: int, dep_id: int) -> Any | HTTPValidationError | None:
        return _remove_dependency.sync(client=self._client, org_id=org_id, service_id=service_id, dep_id=dep_id)

    def update_service(self, org_id: int, service_id: int, *, body: ServiceUpdate) -> HTTPValidationError | ServiceResponse | None:
        return _update_service.sync(client=self._client, org_id=org_id, service_id=service_id, body=body)


class AsyncServices:
    def __init__(self, client) -> None:
        self._client = client

    async def add_dependency(self, org_id: int, service_id: int, *, body: DependencyCreate) -> Any | HTTPValidationError | None:
        return await _add_dependency.asyncio(client=self._client, org_id=org_id, service_id=service_id, body=body)

    async def create_service(self, org_id: int, *, body: ServiceCreate) -> HTTPValidationError | ServiceResponse | None:
        return await _create_service.asyncio(client=self._client, org_id=org_id, body=body)

    async def delete_service(self, org_id: int, service_id: int) -> Any | HTTPValidationError | None:
        return await _delete_service.asyncio(client=self._client, org_id=org_id, service_id=service_id)

    async def get_service(self, org_id: int, service_id: int) -> HTTPValidationError | ServiceDetailResponse | None:
        return await _get_service.asyncio(client=self._client, org_id=org_id, service_id=service_id)

    async def list_services(self, org_id: int) -> HTTPValidationError | list[ServiceListItemResponse] | None:
        return await _list_services.asyncio(client=self._client, org_id=org_id)

    async def remove_dependency(self, org_id: int, service_id: int, dep_id: int) -> Any | HTTPValidationError | None:
        return await _remove_dependency.asyncio(client=self._client, org_id=org_id, service_id=service_id, dep_id=dep_id)

    async def update_service(self, org_id: int, service_id: int, *, body: ServiceUpdate) -> HTTPValidationError | ServiceResponse | None:
        return await _update_service.asyncio(client=self._client, org_id=org_id, service_id=service_id, body=body)
