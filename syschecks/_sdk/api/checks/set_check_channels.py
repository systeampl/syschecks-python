from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.check_channel_assignment import CheckChannelAssignment
from ...models.http_validation_error import HTTPValidationError
from ...models.notification_channel_brief import NotificationChannelBrief
from ...types import Response


def _get_kwargs(
    check_id: int,
    *,
    body: CheckChannelAssignment,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/checks/{check_id}/channels".format(
            check_id=quote(str(check_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> HTTPValidationError | list[NotificationChannelBrief] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = NotificationChannelBrief.from_dict(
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
) -> Response[HTTPValidationError | list[NotificationChannelBrief]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    check_id: int,
    *,
    client: AuthenticatedClient,
    body: CheckChannelAssignment,
) -> Response[HTTPValidationError | list[NotificationChannelBrief]]:
    """Set notification channels for check

     Replace all notification channels assigned to a check with the provided list.

    Args:
        check_id (int):
        body (CheckChannelAssignment): Request body for assigning channels to a check.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | list[NotificationChannelBrief]]
    """

    kwargs = _get_kwargs(
        check_id=check_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    check_id: int,
    *,
    client: AuthenticatedClient,
    body: CheckChannelAssignment,
) -> HTTPValidationError | list[NotificationChannelBrief] | None:
    """Set notification channels for check

     Replace all notification channels assigned to a check with the provided list.

    Args:
        check_id (int):
        body (CheckChannelAssignment): Request body for assigning channels to a check.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | list[NotificationChannelBrief]
    """

    return sync_detailed(
        check_id=check_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    check_id: int,
    *,
    client: AuthenticatedClient,
    body: CheckChannelAssignment,
) -> Response[HTTPValidationError | list[NotificationChannelBrief]]:
    """Set notification channels for check

     Replace all notification channels assigned to a check with the provided list.

    Args:
        check_id (int):
        body (CheckChannelAssignment): Request body for assigning channels to a check.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | list[NotificationChannelBrief]]
    """

    kwargs = _get_kwargs(
        check_id=check_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    check_id: int,
    *,
    client: AuthenticatedClient,
    body: CheckChannelAssignment,
) -> HTTPValidationError | list[NotificationChannelBrief] | None:
    """Set notification channels for check

     Replace all notification channels assigned to a check with the provided list.

    Args:
        check_id (int):
        body (CheckChannelAssignment): Request body for assigning channels to a check.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | list[NotificationChannelBrief]
    """

    return (
        await asyncio_detailed(
            check_id=check_id,
            client=client,
            body=body,
        )
    ).parsed
