from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...._files import json_or_bytes

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.maintenance_update_create import MaintenanceUpdateCreate
from ...types import Response


def _get_kwargs(
    page_id: int,
    maintenance_id: int,
    *,
    body: MaintenanceUpdateCreate,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/status-pages/{page_id}/maintenance/{maintenance_id}/updates".format(
            page_id=quote(str(page_id), safe=""),
            maintenance_id=quote(str(maintenance_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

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
    page_id: int,
    maintenance_id: int,
    *,
    client: AuthenticatedClient,
    body: MaintenanceUpdateCreate,
) -> Response[Any | HTTPValidationError]:
    """Post Update

    Args:
        page_id (int):
        maintenance_id (int):
        body (MaintenanceUpdateCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        page_id=page_id,
        maintenance_id=maintenance_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    page_id: int,
    maintenance_id: int,
    *,
    client: AuthenticatedClient,
    body: MaintenanceUpdateCreate,
) -> Any | HTTPValidationError | None:
    """Post Update

    Args:
        page_id (int):
        maintenance_id (int):
        body (MaintenanceUpdateCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | HTTPValidationError
    """

    return sync_detailed(
        page_id=page_id,
        maintenance_id=maintenance_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    page_id: int,
    maintenance_id: int,
    *,
    client: AuthenticatedClient,
    body: MaintenanceUpdateCreate,
) -> Response[Any | HTTPValidationError]:
    """Post Update

    Args:
        page_id (int):
        maintenance_id (int):
        body (MaintenanceUpdateCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        page_id=page_id,
        maintenance_id=maintenance_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    page_id: int,
    maintenance_id: int,
    *,
    client: AuthenticatedClient,
    body: MaintenanceUpdateCreate,
) -> Any | HTTPValidationError | None:
    """Post Update

    Args:
        page_id (int):
        maintenance_id (int):
        body (MaintenanceUpdateCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | HTTPValidationError
    """

    return (
        await asyncio_detailed(
            page_id=page_id,
            maintenance_id=maintenance_id,
            client=client,
            body=body,
        )
    ).parsed
