from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.maintenance_window_response import MaintenanceWindowResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    active_only: bool | Unset = False,
    organization_id: int | None | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["active_only"] = active_only

    json_organization_id: int | None | Unset
    if isinstance(organization_id, Unset):
        json_organization_id = UNSET
    else:
        json_organization_id = organization_id
    params["organization_id"] = json_organization_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/maintenance/",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> HTTPValidationError | list[MaintenanceWindowResponse] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = MaintenanceWindowResponse.from_dict(
                response_200_item_data
            )

            response_200.append(response_200_item)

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
) -> Response[HTTPValidationError | list[MaintenanceWindowResponse]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    active_only: bool | Unset = False,
    organization_id: int | None | Unset = UNSET,
) -> Response[HTTPValidationError | list[MaintenanceWindowResponse]]:
    """List maintenance windows

     Returns maintenance windows scoped to organizations the caller belongs to. Superadmins see all
    (optionally filtered by organization_id).

    Args:
        active_only (bool | Unset):  Default: False.
        organization_id (int | None | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | list[MaintenanceWindowResponse]]
    """

    kwargs = _get_kwargs(
        active_only=active_only,
        organization_id=organization_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    active_only: bool | Unset = False,
    organization_id: int | None | Unset = UNSET,
) -> HTTPValidationError | list[MaintenanceWindowResponse] | None:
    """List maintenance windows

     Returns maintenance windows scoped to organizations the caller belongs to. Superadmins see all
    (optionally filtered by organization_id).

    Args:
        active_only (bool | Unset):  Default: False.
        organization_id (int | None | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | list[MaintenanceWindowResponse]
    """

    return sync_detailed(
        client=client,
        active_only=active_only,
        organization_id=organization_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    active_only: bool | Unset = False,
    organization_id: int | None | Unset = UNSET,
) -> Response[HTTPValidationError | list[MaintenanceWindowResponse]]:
    """List maintenance windows

     Returns maintenance windows scoped to organizations the caller belongs to. Superadmins see all
    (optionally filtered by organization_id).

    Args:
        active_only (bool | Unset):  Default: False.
        organization_id (int | None | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | list[MaintenanceWindowResponse]]
    """

    kwargs = _get_kwargs(
        active_only=active_only,
        organization_id=organization_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    active_only: bool | Unset = False,
    organization_id: int | None | Unset = UNSET,
) -> HTTPValidationError | list[MaintenanceWindowResponse] | None:
    """List maintenance windows

     Returns maintenance windows scoped to organizations the caller belongs to. Superadmins see all
    (optionally filtered by organization_id).

    Args:
        active_only (bool | Unset):  Default: False.
        organization_id (int | None | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | list[MaintenanceWindowResponse]
    """

    return (
        await asyncio_detailed(
            client=client,
            active_only=active_only,
            organization_id=organization_id,
        )
    ).parsed
