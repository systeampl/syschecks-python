from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.maintenance_window_response import MaintenanceWindowResponse
from ...types import Response


def _get_kwargs(
    window_id: int,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/maintenance/{window_id}".format(
            window_id=quote(str(window_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> HTTPValidationError | MaintenanceWindowResponse | None:
    if response.status_code == 200:
        response_200 = MaintenanceWindowResponse.from_dict(response.json())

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
) -> Response[HTTPValidationError | MaintenanceWindowResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    window_id: int,
    *,
    client: AuthenticatedClient,
) -> Response[HTTPValidationError | MaintenanceWindowResponse]:
    """Get maintenance window

     Returns a maintenance window by ID. Caller must be MEMBER+ of the window's organization, or
    superadmin.

    Args:
        window_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | MaintenanceWindowResponse]
    """

    kwargs = _get_kwargs(
        window_id=window_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    window_id: int,
    *,
    client: AuthenticatedClient,
) -> HTTPValidationError | MaintenanceWindowResponse | None:
    """Get maintenance window

     Returns a maintenance window by ID. Caller must be MEMBER+ of the window's organization, or
    superadmin.

    Args:
        window_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | MaintenanceWindowResponse
    """

    return sync_detailed(
        window_id=window_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    window_id: int,
    *,
    client: AuthenticatedClient,
) -> Response[HTTPValidationError | MaintenanceWindowResponse]:
    """Get maintenance window

     Returns a maintenance window by ID. Caller must be MEMBER+ of the window's organization, or
    superadmin.

    Args:
        window_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | MaintenanceWindowResponse]
    """

    kwargs = _get_kwargs(
        window_id=window_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    window_id: int,
    *,
    client: AuthenticatedClient,
) -> HTTPValidationError | MaintenanceWindowResponse | None:
    """Get maintenance window

     Returns a maintenance window by ID. Caller must be MEMBER+ of the window's organization, or
    superadmin.

    Args:
        window_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | MaintenanceWindowResponse
    """

    return (
        await asyncio_detailed(
            window_id=window_id,
            client=client,
        )
    ).parsed
