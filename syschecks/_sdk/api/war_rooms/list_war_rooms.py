from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...._files import json_or_bytes

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    org_id: int,
    *,
    incident_type: None | str | Unset = UNSET,
    incident_ref_id: int | None | Unset = UNSET,
    active_only: bool | Unset = False,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_incident_type: None | str | Unset
    if isinstance(incident_type, Unset):
        json_incident_type = UNSET
    else:
        json_incident_type = incident_type
    params["incident_type"] = json_incident_type

    json_incident_ref_id: int | None | Unset
    if isinstance(incident_ref_id, Unset):
        json_incident_ref_id = UNSET
    else:
        json_incident_ref_id = incident_ref_id
    params["incident_ref_id"] = json_incident_ref_id

    params["active_only"] = active_only

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/organizations/{org_id}/war-rooms".format(
            org_id=quote(str(org_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | HTTPValidationError | None:
    if response.status_code == 200:
        response_200 = json_or_bytes(response)
        return response_200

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
    *,
    client: AuthenticatedClient,
    incident_type: None | str | Unset = UNSET,
    incident_ref_id: int | None | Unset = UNSET,
    active_only: bool | Unset = False,
) -> Response[Any | HTTPValidationError]:
    """List War Rooms

    Args:
        org_id (int):
        incident_type (None | str | Unset):
        incident_ref_id (int | None | Unset):
        active_only (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        incident_type=incident_type,
        incident_ref_id=incident_ref_id,
        active_only=active_only,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: int,
    *,
    client: AuthenticatedClient,
    incident_type: None | str | Unset = UNSET,
    incident_ref_id: int | None | Unset = UNSET,
    active_only: bool | Unset = False,
) -> Any | HTTPValidationError | None:
    """List War Rooms

    Args:
        org_id (int):
        incident_type (None | str | Unset):
        incident_ref_id (int | None | Unset):
        active_only (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | HTTPValidationError
    """

    return sync_detailed(
        org_id=org_id,
        client=client,
        incident_type=incident_type,
        incident_ref_id=incident_ref_id,
        active_only=active_only,
    ).parsed


async def asyncio_detailed(
    org_id: int,
    *,
    client: AuthenticatedClient,
    incident_type: None | str | Unset = UNSET,
    incident_ref_id: int | None | Unset = UNSET,
    active_only: bool | Unset = False,
) -> Response[Any | HTTPValidationError]:
    """List War Rooms

    Args:
        org_id (int):
        incident_type (None | str | Unset):
        incident_ref_id (int | None | Unset):
        active_only (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        incident_type=incident_type,
        incident_ref_id=incident_ref_id,
        active_only=active_only,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: int,
    *,
    client: AuthenticatedClient,
    incident_type: None | str | Unset = UNSET,
    incident_ref_id: int | None | Unset = UNSET,
    active_only: bool | Unset = False,
) -> Any | HTTPValidationError | None:
    """List War Rooms

    Args:
        org_id (int):
        incident_type (None | str | Unset):
        incident_ref_id (int | None | Unset):
        active_only (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | HTTPValidationError
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            client=client,
            incident_type=incident_type,
            incident_ref_id=incident_ref_id,
            active_only=active_only,
        )
    ).parsed
