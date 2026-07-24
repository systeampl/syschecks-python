from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.check_log_paginated_response import CheckLogPaginatedResponse
from ...models.http_validation_error import HTTPValidationError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    check_id: int,
    *,
    limit: int | Unset = 100,
    offset: int | Unset = 0,
    period: str | Unset = "24h",
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["limit"] = limit

    params["offset"] = offset

    params["period"] = period

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/checks/{check_id}/logs".format(
            check_id=quote(str(check_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> CheckLogPaginatedResponse | HTTPValidationError | None:
    if response.status_code == 200:
        response_200 = CheckLogPaginatedResponse.from_dict(response.json())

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
) -> Response[CheckLogPaginatedResponse | HTTPValidationError]:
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
    limit: int | Unset = 100,
    offset: int | Unset = 0,
    period: str | Unset = "24h",
) -> Response[CheckLogPaginatedResponse | HTTPValidationError]:
    """Get check logs

     Retrieves paginated logs for a specific check, ordered by timestamp in descending order. Supports
    infinite scroll with offset-based pagination.

    Args:
        check_id (int):
        limit (int | Unset):  Default: 100.
        offset (int | Unset):  Default: 0.
        period (str | Unset):  Default: '24h'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CheckLogPaginatedResponse | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        check_id=check_id,
        limit=limit,
        offset=offset,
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
    limit: int | Unset = 100,
    offset: int | Unset = 0,
    period: str | Unset = "24h",
) -> CheckLogPaginatedResponse | HTTPValidationError | None:
    """Get check logs

     Retrieves paginated logs for a specific check, ordered by timestamp in descending order. Supports
    infinite scroll with offset-based pagination.

    Args:
        check_id (int):
        limit (int | Unset):  Default: 100.
        offset (int | Unset):  Default: 0.
        period (str | Unset):  Default: '24h'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CheckLogPaginatedResponse | HTTPValidationError
    """

    return sync_detailed(
        check_id=check_id,
        client=client,
        limit=limit,
        offset=offset,
        period=period,
    ).parsed


async def asyncio_detailed(
    check_id: int,
    *,
    client: AuthenticatedClient,
    limit: int | Unset = 100,
    offset: int | Unset = 0,
    period: str | Unset = "24h",
) -> Response[CheckLogPaginatedResponse | HTTPValidationError]:
    """Get check logs

     Retrieves paginated logs for a specific check, ordered by timestamp in descending order. Supports
    infinite scroll with offset-based pagination.

    Args:
        check_id (int):
        limit (int | Unset):  Default: 100.
        offset (int | Unset):  Default: 0.
        period (str | Unset):  Default: '24h'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CheckLogPaginatedResponse | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        check_id=check_id,
        limit=limit,
        offset=offset,
        period=period,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    check_id: int,
    *,
    client: AuthenticatedClient,
    limit: int | Unset = 100,
    offset: int | Unset = 0,
    period: str | Unset = "24h",
) -> CheckLogPaginatedResponse | HTTPValidationError | None:
    """Get check logs

     Retrieves paginated logs for a specific check, ordered by timestamp in descending order. Supports
    infinite scroll with offset-based pagination.

    Args:
        check_id (int):
        limit (int | Unset):  Default: 100.
        offset (int | Unset):  Default: 0.
        period (str | Unset):  Default: '24h'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CheckLogPaginatedResponse | HTTPValidationError
    """

    return (
        await asyncio_detailed(
            check_id=check_id,
            client=client,
            limit=limit,
            offset=offset,
            period=period,
        )
    ).parsed
