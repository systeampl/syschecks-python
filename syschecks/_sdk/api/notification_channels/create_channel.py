from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.notification_channel_create import NotificationChannelCreate
from ...models.notification_channel_response import NotificationChannelResponse
from ...types import Response


def _get_kwargs(
    *,
    body: NotificationChannelCreate,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/notification-channels/",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> HTTPValidationError | NotificationChannelResponse | None:
    if response.status_code == 201:
        response_201 = NotificationChannelResponse.from_dict(response.json())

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
) -> Response[HTTPValidationError | NotificationChannelResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: NotificationChannelCreate,
) -> Response[HTTPValidationError | NotificationChannelResponse]:
    """Create Channel

     Create a new notification channel.

    If organization_id is provided, creates an org-scoped channel (requires OWNER/ADMIN role).
    Otherwise creates a personal (user-scoped) channel.

    Args:
        body (NotificationChannelCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | NotificationChannelResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: NotificationChannelCreate,
) -> HTTPValidationError | NotificationChannelResponse | None:
    """Create Channel

     Create a new notification channel.

    If organization_id is provided, creates an org-scoped channel (requires OWNER/ADMIN role).
    Otherwise creates a personal (user-scoped) channel.

    Args:
        body (NotificationChannelCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | NotificationChannelResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: NotificationChannelCreate,
) -> Response[HTTPValidationError | NotificationChannelResponse]:
    """Create Channel

     Create a new notification channel.

    If organization_id is provided, creates an org-scoped channel (requires OWNER/ADMIN role).
    Otherwise creates a personal (user-scoped) channel.

    Args:
        body (NotificationChannelCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | NotificationChannelResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: NotificationChannelCreate,
) -> HTTPValidationError | NotificationChannelResponse | None:
    """Create Channel

     Create a new notification channel.

    If organization_id is provided, creates an org-scoped channel (requires OWNER/ADMIN role).
    Otherwise creates a personal (user-scoped) channel.

    Args:
        body (NotificationChannelCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | NotificationChannelResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
