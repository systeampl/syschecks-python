"""Auto-generated resource facade. Do not edit by hand."""
from __future__ import annotations

from syschecks._sdk.models.body_upload_attachment_api_organizations_org_id_war_rooms_room_id_attachments_post import BodyUploadAttachmentApiOrganizationsOrgIdWarRoomsRoomIdAttachmentsPost
from syschecks._sdk.models.http_validation_error import HTTPValidationError
from syschecks._sdk.models.post_message_body import PostMessageBody
from syschecks._sdk.models.war_room_create import WarRoomCreate
from syschecks._sdk.models.war_room_member_add import WarRoomMemberAdd
from syschecks._sdk.models.war_room_update import WarRoomUpdate
from syschecks._sdk.types import UNSET
from syschecks._sdk.types import Unset
from typing import Any
from .._sdk.api.war_rooms import add_war_room_member as _add_war_room_member
from .._sdk.api.war_rooms import close_war_room as _close_war_room
from .._sdk.api.war_rooms import create_war_room as _create_war_room
from .._sdk.api.war_rooms import delete_war_room as _delete_war_room
from .._sdk.api.war_rooms import download_attachment as _download_attachment
from .._sdk.api.war_rooms import get_presence as _get_presence
from .._sdk.api.war_rooms import get_war_room as _get_war_room
from .._sdk.api.war_rooms import leave_presence as _leave_presence
from .._sdk.api.war_rooms import list_messages as _list_messages
from .._sdk.api.war_rooms import list_war_room_members as _list_war_room_members
from .._sdk.api.war_rooms import list_war_rooms as _list_war_rooms
from .._sdk.api.war_rooms import ping_presence as _ping_presence
from .._sdk.api.war_rooms import post_message as _post_message
from .._sdk.api.war_rooms import remove_war_room_member as _remove_war_room_member
from .._sdk.api.war_rooms import test_warroom_bot as _test_warroom_bot
from .._sdk.api.war_rooms import unfurl_link as _unfurl_link
from .._sdk.api.war_rooms import update_war_room as _update_war_room
from .._sdk.api.war_rooms import upload_attachment as _upload_attachment


class WarRooms:
    def __init__(self, client) -> None:
        self._client = client

    def add_war_room_member(self, org_id: int, room_id: int, *, body: WarRoomMemberAdd) -> Any | HTTPValidationError | None:
        return _add_war_room_member.sync(client=self._client, org_id=org_id, room_id=room_id, body=body)

    def close_war_room(self, org_id: int, room_id: int) -> Any | HTTPValidationError | None:
        return _close_war_room.sync(client=self._client, org_id=org_id, room_id=room_id)

    def create_war_room(self, org_id: int, *, body: WarRoomCreate) -> Any | HTTPValidationError | None:
        return _create_war_room.sync(client=self._client, org_id=org_id, body=body)

    def delete_war_room(self, org_id: int, room_id: int) -> Any | HTTPValidationError | None:
        return _delete_war_room.sync(client=self._client, org_id=org_id, room_id=room_id)

    def download_attachment(self, org_id: int, room_id: int, attachment_id: int) -> Any | HTTPValidationError | None:
        return _download_attachment.sync(client=self._client, org_id=org_id, room_id=room_id, attachment_id=attachment_id)

    def get_presence(self, org_id: int, room_id: int) -> Any | HTTPValidationError | None:
        return _get_presence.sync(client=self._client, org_id=org_id, room_id=room_id)

    def get_war_room(self, org_id: int, room_id: int) -> Any | HTTPValidationError | None:
        return _get_war_room.sync(client=self._client, org_id=org_id, room_id=room_id)

    def leave_presence(self, org_id: int, room_id: int) -> Any | HTTPValidationError | None:
        return _leave_presence.sync(client=self._client, org_id=org_id, room_id=room_id)

    def list_messages(self, org_id: int, room_id: int, *, limit: int | Unset = 50, before_id: int | Unset | None = UNSET) -> Any | HTTPValidationError | None:
        return _list_messages.sync(client=self._client, org_id=org_id, room_id=room_id, limit=limit, before_id=before_id)

    def list_war_room_members(self, org_id: int, room_id: int) -> Any | HTTPValidationError | None:
        return _list_war_room_members.sync(client=self._client, org_id=org_id, room_id=room_id)

    def list_war_rooms(self, org_id: int, *, incident_type: str | Unset | None = UNSET, incident_ref_id: int | Unset | None = UNSET, active_only: bool | Unset = False) -> Any | HTTPValidationError | None:
        return _list_war_rooms.sync(client=self._client, org_id=org_id, incident_type=incident_type, incident_ref_id=incident_ref_id, active_only=active_only)

    def ping_presence(self, org_id: int, room_id: int) -> Any | HTTPValidationError | None:
        return _ping_presence.sync(client=self._client, org_id=org_id, room_id=room_id)

    def post_message(self, org_id: int, room_id: int, *, body: PostMessageBody) -> Any | HTTPValidationError | None:
        return _post_message.sync(client=self._client, org_id=org_id, room_id=room_id, body=body)

    def remove_war_room_member(self, org_id: int, room_id: int, member_id: int) -> Any | HTTPValidationError | None:
        return _remove_war_room_member.sync(client=self._client, org_id=org_id, room_id=room_id, member_id=member_id)

    def test_warroom_bot(self, org_id: int, *, provider: str | Unset | None = UNSET) -> Any | HTTPValidationError | None:
        return _test_warroom_bot.sync(client=self._client, org_id=org_id, provider=provider)

    def unfurl_link(self, org_id: int, room_id: int, *, url_query: str) -> Any | HTTPValidationError | None:
        return _unfurl_link.sync(client=self._client, org_id=org_id, room_id=room_id, url_query=url_query)

    def update_war_room(self, org_id: int, room_id: int, *, body: WarRoomUpdate) -> Any | HTTPValidationError | None:
        return _update_war_room.sync(client=self._client, org_id=org_id, room_id=room_id, body=body)

    def upload_attachment(self, org_id: int, room_id: int, *, body: BodyUploadAttachmentApiOrganizationsOrgIdWarRoomsRoomIdAttachmentsPost) -> Any | HTTPValidationError | None:
        return _upload_attachment.sync(client=self._client, org_id=org_id, room_id=room_id, body=body)


class AsyncWarRooms:
    def __init__(self, client) -> None:
        self._client = client

    async def add_war_room_member(self, org_id: int, room_id: int, *, body: WarRoomMemberAdd) -> Any | HTTPValidationError | None:
        return await _add_war_room_member.asyncio(client=self._client, org_id=org_id, room_id=room_id, body=body)

    async def close_war_room(self, org_id: int, room_id: int) -> Any | HTTPValidationError | None:
        return await _close_war_room.asyncio(client=self._client, org_id=org_id, room_id=room_id)

    async def create_war_room(self, org_id: int, *, body: WarRoomCreate) -> Any | HTTPValidationError | None:
        return await _create_war_room.asyncio(client=self._client, org_id=org_id, body=body)

    async def delete_war_room(self, org_id: int, room_id: int) -> Any | HTTPValidationError | None:
        return await _delete_war_room.asyncio(client=self._client, org_id=org_id, room_id=room_id)

    async def download_attachment(self, org_id: int, room_id: int, attachment_id: int) -> Any | HTTPValidationError | None:
        return await _download_attachment.asyncio(client=self._client, org_id=org_id, room_id=room_id, attachment_id=attachment_id)

    async def get_presence(self, org_id: int, room_id: int) -> Any | HTTPValidationError | None:
        return await _get_presence.asyncio(client=self._client, org_id=org_id, room_id=room_id)

    async def get_war_room(self, org_id: int, room_id: int) -> Any | HTTPValidationError | None:
        return await _get_war_room.asyncio(client=self._client, org_id=org_id, room_id=room_id)

    async def leave_presence(self, org_id: int, room_id: int) -> Any | HTTPValidationError | None:
        return await _leave_presence.asyncio(client=self._client, org_id=org_id, room_id=room_id)

    async def list_messages(self, org_id: int, room_id: int, *, limit: int | Unset = 50, before_id: int | Unset | None = UNSET) -> Any | HTTPValidationError | None:
        return await _list_messages.asyncio(client=self._client, org_id=org_id, room_id=room_id, limit=limit, before_id=before_id)

    async def list_war_room_members(self, org_id: int, room_id: int) -> Any | HTTPValidationError | None:
        return await _list_war_room_members.asyncio(client=self._client, org_id=org_id, room_id=room_id)

    async def list_war_rooms(self, org_id: int, *, incident_type: str | Unset | None = UNSET, incident_ref_id: int | Unset | None = UNSET, active_only: bool | Unset = False) -> Any | HTTPValidationError | None:
        return await _list_war_rooms.asyncio(client=self._client, org_id=org_id, incident_type=incident_type, incident_ref_id=incident_ref_id, active_only=active_only)

    async def ping_presence(self, org_id: int, room_id: int) -> Any | HTTPValidationError | None:
        return await _ping_presence.asyncio(client=self._client, org_id=org_id, room_id=room_id)

    async def post_message(self, org_id: int, room_id: int, *, body: PostMessageBody) -> Any | HTTPValidationError | None:
        return await _post_message.asyncio(client=self._client, org_id=org_id, room_id=room_id, body=body)

    async def remove_war_room_member(self, org_id: int, room_id: int, member_id: int) -> Any | HTTPValidationError | None:
        return await _remove_war_room_member.asyncio(client=self._client, org_id=org_id, room_id=room_id, member_id=member_id)

    async def test_warroom_bot(self, org_id: int, *, provider: str | Unset | None = UNSET) -> Any | HTTPValidationError | None:
        return await _test_warroom_bot.asyncio(client=self._client, org_id=org_id, provider=provider)

    async def unfurl_link(self, org_id: int, room_id: int, *, url_query: str) -> Any | HTTPValidationError | None:
        return await _unfurl_link.asyncio(client=self._client, org_id=org_id, room_id=room_id, url_query=url_query)

    async def update_war_room(self, org_id: int, room_id: int, *, body: WarRoomUpdate) -> Any | HTTPValidationError | None:
        return await _update_war_room.asyncio(client=self._client, org_id=org_id, room_id=room_id, body=body)

    async def upload_attachment(self, org_id: int, room_id: int, *, body: BodyUploadAttachmentApiOrganizationsOrgIdWarRoomsRoomIdAttachmentsPost) -> Any | HTTPValidationError | None:
        return await _upload_attachment.asyncio(client=self._client, org_id=org_id, room_id=room_id, body=body)
