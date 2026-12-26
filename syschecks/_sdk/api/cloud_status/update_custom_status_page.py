from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...._files import json_or_bytes

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.custom_status_page_update import CustomStatusPageUpdate
from ...models.http_validation_error import HTTPValidationError
from ...types import Response


def _get_kwargs(
    org_id: int,
    page_id: int,
    *,
    body: CustomStatusPageUpdate,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/organizations/{org_id}/custom-status-pages/{page_id}".format(
            org_id=quote(str(org_id), safe=""),
            page_id=quote(str(page_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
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
    page_id: int,
    *,
    client: AuthenticatedClient,
    body: CustomStatusPageUpdate,
) -> Response[Any | HTTPValidationError]:
    """Update a custom status page

    Args:
        org_id (int):
        page_id (int):
        body (CustomStatusPageUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        page_id=page_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: int,
    page_id: int,
    *,
    client: AuthenticatedClient,
    body: CustomStatusPageUpdate,
) -> Any | HTTPValidationError | None:
    """Update a custom status page

    Args:
        org_id (int):
        page_id (int):
        body (CustomStatusPageUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | HTTPValidationError
    """

    return sync_detailed(
        org_id=org_id,
        page_id=page_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    org_id: int,
    page_id: int,
    *,
    client: AuthenticatedClient,
    body: CustomStatusPageUpdate,
) -> Response[Any | HTTPValidationError]:
    """Update a custom status page

    Args:
        org_id (int):
        page_id (int):
        body (CustomStatusPageUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        page_id=page_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: int,
    page_id: int,
    *,
    client: AuthenticatedClient,
    body: CustomStatusPageUpdate,
) -> Any | HTTPValidationError | None:
    """Update a custom status page

    Args:
        org_id (int):
        page_id (int):
        body (CustomStatusPageUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | HTTPValidationError
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            page_id=page_id,
            client=client,
            body=body,
        )
    ).parsed
