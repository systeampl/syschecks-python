"""Auto-generated resource facade. Do not edit by hand."""
from __future__ import annotations

from syschecks._sdk.models.channel_test_response import ChannelTestResponse
from syschecks._sdk.models.http_validation_error import HTTPValidationError
from syschecks._sdk.models.notification_channel_create import NotificationChannelCreate
from syschecks._sdk.models.notification_channel_response import NotificationChannelResponse
from syschecks._sdk.models.notification_channel_update import NotificationChannelUpdate
from syschecks._sdk.types import UNSET
from syschecks._sdk.types import Unset
from typing import Any
from .._sdk.api.notification_channels import create_channel as _create_channel
from .._sdk.api.notification_channels import delete_channel as _delete_channel
from .._sdk.api.notification_channels import get_channel as _get_channel
from .._sdk.api.notification_channels import list_channels as _list_channels
from .._sdk.api.notification_channels import test_channel as _test_channel
from .._sdk.api.notification_channels import update_channel as _update_channel


class NotificationChannels:
    def __init__(self, client) -> None:
        self._client = client

    def create_channel(self, *, body: NotificationChannelCreate) -> HTTPValidationError | NotificationChannelResponse | None:
        return _create_channel.sync(client=self._client, body=body)

    def delete_channel(self, channel_id: int, *, acknowledge_zero_routes: bool | Unset = False) -> Any | HTTPValidationError | None:
        return _delete_channel.sync(client=self._client, channel_id=channel_id, acknowledge_zero_routes=acknowledge_zero_routes)

    def get_channel(self, channel_id: int) -> HTTPValidationError | NotificationChannelResponse | None:
        return _get_channel.sync(client=self._client, channel_id=channel_id)

    def list_channels(self, *, org_id: int | Unset | None = UNSET, include_personal: bool | Unset = True, include_org: bool | Unset = True) -> HTTPValidationError | list[NotificationChannelResponse] | None:
        return _list_channels.sync(client=self._client, org_id=org_id, include_personal=include_personal, include_org=include_org)

    def test_channel(self, channel_id: int) -> ChannelTestResponse | HTTPValidationError | None:
        return _test_channel.sync(client=self._client, channel_id=channel_id)

    def update_channel(self, channel_id: int, *, body: NotificationChannelUpdate, acknowledge_zero_routes: bool | Unset = False) -> HTTPValidationError | NotificationChannelResponse | None:
        return _update_channel.sync(client=self._client, channel_id=channel_id, body=body, acknowledge_zero_routes=acknowledge_zero_routes)


class AsyncNotificationChannels:
    def __init__(self, client) -> None:
        self._client = client

    async def create_channel(self, *, body: NotificationChannelCreate) -> HTTPValidationError | NotificationChannelResponse | None:
        return await _create_channel.asyncio(client=self._client, body=body)

    async def delete_channel(self, channel_id: int, *, acknowledge_zero_routes: bool | Unset = False) -> Any | HTTPValidationError | None:
        return await _delete_channel.asyncio(client=self._client, channel_id=channel_id, acknowledge_zero_routes=acknowledge_zero_routes)

    async def get_channel(self, channel_id: int) -> HTTPValidationError | NotificationChannelResponse | None:
        return await _get_channel.asyncio(client=self._client, channel_id=channel_id)

    async def list_channels(self, *, org_id: int | Unset | None = UNSET, include_personal: bool | Unset = True, include_org: bool | Unset = True) -> HTTPValidationError | list[NotificationChannelResponse] | None:
        return await _list_channels.asyncio(client=self._client, org_id=org_id, include_personal=include_personal, include_org=include_org)

    async def test_channel(self, channel_id: int) -> ChannelTestResponse | HTTPValidationError | None:
        return await _test_channel.asyncio(client=self._client, channel_id=channel_id)

    async def update_channel(self, channel_id: int, *, body: NotificationChannelUpdate, acknowledge_zero_routes: bool | Unset = False) -> HTTPValidationError | NotificationChannelResponse | None:
        return await _update_channel.asyncio(client=self._client, channel_id=channel_id, body=body, acknowledge_zero_routes=acknowledge_zero_routes)
