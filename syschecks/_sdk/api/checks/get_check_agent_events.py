from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.check_agent_event_response import CheckAgentEventResponse
from ...models.http_validation_error import HTTPValidationError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    check_id: int,
    *,
    period: str | Unset = "24h",
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["period"] = period

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/checks/{check_id}/agent-events".format(
            check_id=quote(str(check_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> HTTPValidationError | list[CheckAgentEventResponse] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = CheckAgentEventResponse.from_dict(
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
) -> Response[HTTPValidationError | list[CheckAgentEventResponse]]:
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
    period: str | Unset = "24h",
) -> Response[HTTPValidationError | list[CheckAgentEventResponse]]:
    """Get private agent liveness events

     When a private agent of the check stopped reporting and when it reported again, newest first, within
    the period (24h, 7d, 30d, 90d). Not status transitions: uptime and SLA ignore them.

    Args:
        check_id (int):
        period (str | Unset):  Default: '24h'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | list[CheckAgentEventResponse]]
    """

    kwargs = _get_kwargs(
        check_id=check_id,
        period=period,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    check_id: int,
    *,
    client: AuthenticatedClient,
    period: str | Unset = "24h",
) -> HTTPValidationError | list[CheckAgentEventResponse] | None:
    """Get private agent liveness events

     When a private agent of the check stopped reporting and when it reported again, newest first, within
    the period (24h, 7d, 30d, 90d). Not status transitions: uptime and SLA ignore them.

    Args:
        check_id (int):
        period (str | Unset):  Default: '24h'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | list[CheckAgentEventResponse]
    """

    return sync_detailed(
        check_id=check_id,
        client=client,
        period=period,
    ).parsed


async def asyncio_detailed(
    check_id: int,
    *,
    client: AuthenticatedClient,
    period: str | Unset = "24h",
) -> Response[HTTPValidationError | list[CheckAgentEventResponse]]:
    """Get private agent liveness events

     When a private agent of the check stopped reporting and when it reported again, newest first, within
    the period (24h, 7d, 30d, 90d). Not status transitions: uptime and SLA ignore them.

    Args:
        check_id (int):
        period (str | Unset):  Default: '24h'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | list[CheckAgentEventResponse]]
    """

    kwargs = _get_kwargs(
        check_id=check_id,
        period=period,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    check_id: int,
    *,
    client: AuthenticatedClient,
    period: str | Unset = "24h",
) -> HTTPValidationError | list[CheckAgentEventResponse] | None:
    """Get private agent liveness events

     When a private agent of the check stopped reporting and when it reported again, newest first, within
    the period (24h, 7d, 30d, 90d). Not status transitions: uptime and SLA ignore them.

    Args:
        check_id (int):
        period (str | Unset):  Default: '24h'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | list[CheckAgentEventResponse]
    """

    return (
        await asyncio_detailed(
            check_id=check_id,
            client=client,
            period=period,
        )
    ).parsed
