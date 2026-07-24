from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.personal_access_token_create import PersonalAccessTokenCreate
from ...models.personal_access_token_created_response import (
    PersonalAccessTokenCreatedResponse,
)
from ...types import Response


def _get_kwargs(
    org_id: int,
    *,
    body: PersonalAccessTokenCreate,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/organizations/{org_id}/tokens".format(
            org_id=quote(str(org_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> HTTPValidationError | PersonalAccessTokenCreatedResponse | None:
    if response.status_code == 201:
        response_201 = PersonalAccessTokenCreatedResponse.from_dict(response.json())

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
) -> Response[HTTPValidationError | PersonalAccessTokenCreatedResponse]:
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
    body: PersonalAccessTokenCreate,
) -> Response[HTTPValidationError | PersonalAccessTokenCreatedResponse]:
    """Create Organization Token

     Create a new Personal Access Token for an organization.
    Requires ADMIN access.
    The token is returned ONLY ONCE at creation time.

    Args:
        org_id (int):
        body (PersonalAccessTokenCreate): Create a new Personal Access Token.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | PersonalAccessTokenCreatedResponse]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: int,
    *,
    client: AuthenticatedClient,
    body: PersonalAccessTokenCreate,
) -> HTTPValidationError | PersonalAccessTokenCreatedResponse | None:
    """Create Organization Token

     Create a new Personal Access Token for an organization.
    Requires ADMIN access.
    The token is returned ONLY ONCE at creation time.

    Args:
        org_id (int):
        body (PersonalAccessTokenCreate): Create a new Personal Access Token.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | PersonalAccessTokenCreatedResponse
    """

    return sync_detailed(
        org_id=org_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    org_id: int,
    *,
    client: AuthenticatedClient,
    body: PersonalAccessTokenCreate,
) -> Response[HTTPValidationError | PersonalAccessTokenCreatedResponse]:
    """Create Organization Token

     Create a new Personal Access Token for an organization.
    Requires ADMIN access.
    The token is returned ONLY ONCE at creation time.

    Args:
        org_id (int):
        body (PersonalAccessTokenCreate): Create a new Personal Access Token.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | PersonalAccessTokenCreatedResponse]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: int,
    *,
    client: AuthenticatedClient,
    body: PersonalAccessTokenCreate,
) -> HTTPValidationError | PersonalAccessTokenCreatedResponse | None:
    """Create Organization Token

     Create a new Personal Access Token for an organization.
    Requires ADMIN access.
    The token is returned ONLY ONCE at creation time.

    Args:
        org_id (int):
        body (PersonalAccessTokenCreate): Create a new Personal Access Token.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | PersonalAccessTokenCreatedResponse
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            client=client,
            body=body,
        )
    ).parsed
