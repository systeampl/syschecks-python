"""Auto-generated resource facade. Do not edit by hand."""
from __future__ import annotations

from syschecks._sdk.models.http_validation_error import HTTPValidationError
from syschecks._sdk.models.postmortem_create import PostmortemCreate
from syschecks._sdk.models.postmortem_update import PostmortemUpdate
from syschecks._sdk.models.share_request import ShareRequest
from syschecks._sdk.types import UNSET
from syschecks._sdk.types import Unset
from typing import Any
from .._sdk.api.postmortems import create_postmortem as _create_postmortem
from .._sdk.api.postmortems import delete_postmortem as _delete_postmortem
from .._sdk.api.postmortems import export_postmortem as _export_postmortem
from .._sdk.api.postmortems import get_postmortem as _get_postmortem
from .._sdk.api.postmortems import get_public_postmortem as _get_public_postmortem
from .._sdk.api.postmortems import list_postmortems as _list_postmortems
from .._sdk.api.postmortems import toggle_share as _toggle_share
from .._sdk.api.postmortems import update_postmortem as _update_postmortem


class Postmortems:
    def __init__(self, client) -> None:
        self._client = client

    def create_postmortem(self, org_id: int, *, body: PostmortemCreate) -> Any | HTTPValidationError | None:
        return _create_postmortem.sync(client=self._client, org_id=org_id, body=body)

    def delete_postmortem(self, org_id: int, pm_id: int) -> Any | HTTPValidationError | None:
        return _delete_postmortem.sync(client=self._client, org_id=org_id, pm_id=pm_id)

    def export_postmortem(self, org_id: int, pm_id: int, *, format_: str) -> Any | HTTPValidationError | None:
        return _export_postmortem.sync(client=self._client, org_id=org_id, pm_id=pm_id, format_=format_)

    def get_postmortem(self, org_id: int, pm_id: int) -> Any | HTTPValidationError | None:
        return _get_postmortem.sync(client=self._client, org_id=org_id, pm_id=pm_id)

    def get_public_postmortem(self, share_token: str) -> Any | HTTPValidationError | None:
        return _get_public_postmortem.sync(client=self._client, share_token=share_token)

    def list_postmortems(self, org_id: int, *, status: str | Unset | None = UNSET, limit: int | Unset = 50, offset: int | Unset = 0) -> Any | HTTPValidationError | None:
        return _list_postmortems.sync(client=self._client, org_id=org_id, status=status, limit=limit, offset=offset)

    def toggle_share(self, org_id: int, pm_id: int, *, body: ShareRequest | Unset | None = UNSET) -> Any | HTTPValidationError | None:
        return _toggle_share.sync(client=self._client, org_id=org_id, pm_id=pm_id, body=body)

    def update_postmortem(self, org_id: int, pm_id: int, *, body: PostmortemUpdate) -> Any | HTTPValidationError | None:
        return _update_postmortem.sync(client=self._client, org_id=org_id, pm_id=pm_id, body=body)


class AsyncPostmortems:
    def __init__(self, client) -> None:
        self._client = client

    async def create_postmortem(self, org_id: int, *, body: PostmortemCreate) -> Any | HTTPValidationError | None:
        return await _create_postmortem.asyncio(client=self._client, org_id=org_id, body=body)

    async def delete_postmortem(self, org_id: int, pm_id: int) -> Any | HTTPValidationError | None:
        return await _delete_postmortem.asyncio(client=self._client, org_id=org_id, pm_id=pm_id)

    async def export_postmortem(self, org_id: int, pm_id: int, *, format_: str) -> Any | HTTPValidationError | None:
        return await _export_postmortem.asyncio(client=self._client, org_id=org_id, pm_id=pm_id, format_=format_)

    async def get_postmortem(self, org_id: int, pm_id: int) -> Any | HTTPValidationError | None:
        return await _get_postmortem.asyncio(client=self._client, org_id=org_id, pm_id=pm_id)

    async def get_public_postmortem(self, share_token: str) -> Any | HTTPValidationError | None:
        return await _get_public_postmortem.asyncio(client=self._client, share_token=share_token)

    async def list_postmortems(self, org_id: int, *, status: str | Unset | None = UNSET, limit: int | Unset = 50, offset: int | Unset = 0) -> Any | HTTPValidationError | None:
        return await _list_postmortems.asyncio(client=self._client, org_id=org_id, status=status, limit=limit, offset=offset)

    async def toggle_share(self, org_id: int, pm_id: int, *, body: ShareRequest | Unset | None = UNSET) -> Any | HTTPValidationError | None:
        return await _toggle_share.asyncio(client=self._client, org_id=org_id, pm_id=pm_id, body=body)

    async def update_postmortem(self, org_id: int, pm_id: int, *, body: PostmortemUpdate) -> Any | HTTPValidationError | None:
        return await _update_postmortem.asyncio(client=self._client, org_id=org_id, pm_id=pm_id, body=body)
