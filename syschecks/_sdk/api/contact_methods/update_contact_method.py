from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.contact_method_response import ContactMethodResponse
from ...models.contact_method_update import ContactMethodUpdate
from ...models.http_validation_error import HTTPValidationError
from ...types import Response


def _get_kwargs(
    method_id: int,
    *,
    body: ContactMethodUpdate,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/api/profile/contact-methods/{method_id}".format(
            method_id=quote(str(method_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ContactMethodResponse | HTTPValidationError | None:
    if response.status_code == 200:
        response_200 = ContactMethodResponse.from_dict(response.json())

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
) -> Response[ContactMethodResponse | HTTPValidationError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    method_id: int,
    *,
    client: AuthenticatedClient,
    body: ContactMethodUpdate,
) -> Response[ContactMethodResponse | HTTPValidationError]:
    """Update Contact Method

    Args:
        method_id (int):
        body (ContactMethodUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ContactMethodResponse | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        method_id=method_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    method_id: int,
    *,
    client: AuthenticatedClient,
    body: ContactMethodUpdate,
) -> ContactMethodResponse | HTTPValidationError | None:
    """Update Contact Method

    Args:
        method_id (int):
        body (ContactMethodUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ContactMethodResponse | HTTPValidationError
    """

    return sync_detailed(
        method_id=method_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    method_id: int,
    *,
    client: AuthenticatedClient,
    body: ContactMethodUpdate,
) -> Response[ContactMethodResponse | HTTPValidationError]:
    """Update Contact Method

    Args:
        method_id (int):
        body (ContactMethodUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ContactMethodResponse | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        method_id=method_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    method_id: int,
    *,
    client: AuthenticatedClient,
    body: ContactMethodUpdate,
) -> ContactMethodResponse | HTTPValidationError | None:
    """Update Contact Method

    Args:
        method_id (int):
        body (ContactMethodUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ContactMethodResponse | HTTPValidationError
    """

    return (
        await asyncio_detailed(
            method_id=method_id,
            client=client,
            body=body,
        )
    ).parsed
