from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...._files import json_or_bytes

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    check_id: int,
    *,
    limit: int | Unset = 20,
    period: str | Unset = "90d",
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["limit"] = limit

    params["period"] = period

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/checks/{check_id}/incidents".format(
            check_id=quote(str(check_id), safe=""),
        ),
        "params": params,
    }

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
    check_id: int,
    *,
    client: AuthenticatedClient,
    limit: int | Unset = 20,
    period: str | Unset = "90d",
) -> Response[Any | HTTPValidationError]:
    """Get check incidents

     Retrieves downtime incidents with duration for a specific check.

    Args:
        check_id (int):
        limit (int | Unset):  Default: 20.
        period (str | Unset):  Default: '90d'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        check_id=check_id,
        limit=limit,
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
    limit: int | Unset = 20,
    period: str | Unset = "90d",
) -> Any | HTTPValidationError | None:
    """Get check incidents

     Retrieves downtime incidents with duration for a specific check.

    Args:
        check_id (int):
        limit (int | Unset):  Default: 20.
        period (str | Unset):  Default: '90d'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | HTTPValidationError
    """

    return sync_detailed(
        check_id=check_id,
        client=client,
        limit=limit,
        period=period,
    ).parsed


async def asyncio_detailed(
    check_id: int,
    *,
    client: AuthenticatedClient,
    limit: int | Unset = 20,
    period: str | Unset = "90d",
) -> Response[Any | HTTPValidationError]:
    """Get check incidents

     Retrieves downtime incidents with duration for a specific check.

    Args:
        check_id (int):
        limit (int | Unset):  Default: 20.
        period (str | Unset):  Default: '90d'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        check_id=check_id,
        limit=limit,
        period=period,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    check_id: int,
    *,
    client: AuthenticatedClient,
    limit: int | Unset = 20,
    period: str | Unset = "90d",
) -> Any | HTTPValidationError | None:
    """Get check incidents

     Retrieves downtime incidents with duration for a specific check.

    Args:
        check_id (int):
        limit (int | Unset):  Default: 20.
        period (str | Unset):  Default: '90d'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | HTTPValidationError
    """

    return (
        await asyncio_detailed(
            check_id=check_id,
            client=client,
            limit=limit,
            period=period,
        )
    ).parsed
