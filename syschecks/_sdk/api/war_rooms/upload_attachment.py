from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...._files import json_or_bytes

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.body_upload_attachment_api_organizations_org_id_war_rooms_room_id_attachments_post import (
    BodyUploadAttachmentApiOrganizationsOrgIdWarRoomsRoomIdAttachmentsPost,
)
from ...models.http_validation_error import HTTPValidationError
from ...types import Response


def _get_kwargs(
    org_id: int,
    room_id: int,
    *,
    body: BodyUploadAttachmentApiOrganizationsOrgIdWarRoomsRoomIdAttachmentsPost,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/organizations/{org_id}/war-rooms/{room_id}/attachments".format(
            org_id=quote(str(org_id), safe=""),
            room_id=quote(str(room_id), safe=""),
        ),
    }

    _kwargs["files"] = body.to_multipart()

    headers["Content-Type"] = "multipart/form-data; boundary=+++"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | HTTPValidationError | None:
    if response.status_code == 201:
        response_201 = json_or_bytes(response)
        return response_201

    if response.status_code == 422:
        response_422 = HTTPValidationError.from_dict(response.json())

        return response_422

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | HTTPValidationError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org_id: int,
    room_id: int,
    *,
    client: AuthenticatedClient,
    body: BodyUploadAttachmentApiOrganizationsOrgIdWarRoomsRoomIdAttachmentsPost,
) -> Response[Any | HTTPValidationError]:
    """Upload Attachment

    Args:
        org_id (int):
        room_id (int):
        body (BodyUploadAttachmentApiOrganizationsOrgIdWarRoomsRoomIdAttachmentsPost):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        room_id=room_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: int,
    room_id: int,
    *,
    client: AuthenticatedClient,
    body: BodyUploadAttachmentApiOrganizationsOrgIdWarRoomsRoomIdAttachmentsPost,
) -> Any | HTTPValidationError | None:
    """Upload Attachment

    Args:
        org_id (int):
        room_id (int):
        body (BodyUploadAttachmentApiOrganizationsOrgIdWarRoomsRoomIdAttachmentsPost):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | HTTPValidationError
    """

    return sync_detailed(
        org_id=org_id,
        room_id=room_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    org_id: int,
    room_id: int,
    *,
    client: AuthenticatedClient,
    body: BodyUploadAttachmentApiOrganizationsOrgIdWarRoomsRoomIdAttachmentsPost,
) -> Response[Any | HTTPValidationError]:
    """Upload Attachment

    Args:
        org_id (int):
        room_id (int):
        body (BodyUploadAttachmentApiOrganizationsOrgIdWarRoomsRoomIdAttachmentsPost):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        room_id=room_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: int,
    room_id: int,
    *,
    client: AuthenticatedClient,
    body: BodyUploadAttachmentApiOrganizationsOrgIdWarRoomsRoomIdAttachmentsPost,
) -> Any | HTTPValidationError | None:
    """Upload Attachment

    Args:
        org_id (int):
        room_id (int):
        body (BodyUploadAttachmentApiOrganizationsOrgIdWarRoomsRoomIdAttachmentsPost):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | HTTPValidationError
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            room_id=room_id,
            client=client,
            body=body,
        )
    ).parsed
