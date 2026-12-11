"""Auto-generated resource facade. Do not edit by hand."""
from __future__ import annotations

from syschecks._sdk.models.http_validation_error import HTTPValidationError
from syschecks._sdk.models.integration_key_create import IntegrationKeyCreate
from syschecks._sdk.models.integration_key_update import IntegrationKeyUpdate
from typing import Any
from .._sdk.api.integration_keys import create_integration_key as _create_integration_key
from .._sdk.api.integration_keys import list_integration_keys as _list_integration_keys
from .._sdk.api.integration_keys import revoke_integration_key as _revoke_integration_key
from .._sdk.api.integration_keys import update_integration_key as _update_integration_key


class IntegrationKeys:
    def __init__(self, client) -> None:
        self._client = client

    def create_integration_key(self, org_id: int, *, body: IntegrationKeyCreate) -> Any | HTTPValidationError | None:
        return _create_integration_key.sync(client=self._client, org_id=org_id, body=body)

    def list_integration_keys(self, org_id: int) -> Any | HTTPValidationError | None:
        return _list_integration_keys.sync(client=self._client, org_id=org_id)

    def revoke_integration_key(self, org_id: int, key_id: int) -> Any | HTTPValidationError | None:
        return _revoke_integration_key.sync(client=self._client, org_id=org_id, key_id=key_id)

    def update_integration_key(self, org_id: int, key_id: int, *, body: IntegrationKeyUpdate) -> Any | HTTPValidationError | None:
        return _update_integration_key.sync(client=self._client, org_id=org_id, key_id=key_id, body=body)


class AsyncIntegrationKeys:
    def __init__(self, client) -> None:
        self._client = client

    async def create_integration_key(self, org_id: int, *, body: IntegrationKeyCreate) -> Any | HTTPValidationError | None:
        return await _create_integration_key.asyncio(client=self._client, org_id=org_id, body=body)

    async def list_integration_keys(self, org_id: int) -> Any | HTTPValidationError | None:
        return await _list_integration_keys.asyncio(client=self._client, org_id=org_id)

    async def revoke_integration_key(self, org_id: int, key_id: int) -> Any | HTTPValidationError | None:
        return await _revoke_integration_key.asyncio(client=self._client, org_id=org_id, key_id=key_id)

    async def update_integration_key(self, org_id: int, key_id: int, *, body: IntegrationKeyUpdate) -> Any | HTTPValidationError | None:
        return await _update_integration_key.asyncio(client=self._client, org_id=org_id, key_id=key_id, body=body)
