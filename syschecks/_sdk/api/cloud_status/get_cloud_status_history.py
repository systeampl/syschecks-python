from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.cloud_status_history_response import CloudStatusHistoryResponse
from ...models.http_validation_error import HTTPValidationError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    provider: str,
    *,
    days: int | Unset = 30,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["days"] = days

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/cloud-status/{provider}/history".format(
            provider=quote(str(provider), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> CloudStatusHistoryResponse | HTTPValidationError | None:
    if response.status_code == 200:
        response_200 = CloudStatusHistoryResponse.from_dict(response.json())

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
) -> Response[CloudStatusHistoryResponse | HTTPValidationError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    provider: str,
    *,
    client: AuthenticatedClient,
    days: int | Unset = 30,
) -> Response[CloudStatusHistoryResponse | HTTPValidationError]:
    """Status history of a cloud provider

     Status changes of a built-in cloud provider over the last `days` days, newest first. `observed_at`
    is when SysChecks saw the change; `reported_at` is the vendor's first written update of its earliest
    open incident, when the status page exposes it.

    Args:
        provider (str):
        days (int | Unset):  Default: 30.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CloudStatusHistoryResponse | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        provider=provider,
        days=days,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    provider: str,
    *,
    client: AuthenticatedClient,
    days: int | Unset = 30,
) -> CloudStatusHistoryResponse | HTTPValidationError | None:
    """Status history of a cloud provider

     Status changes of a built-in cloud provider over the last `days` days, newest first. `observed_at`
    is when SysChecks saw the change; `reported_at` is the vendor's first written update of its earliest
    open incident, when the status page exposes it.

    Args:
        provider (str):
        days (int | Unset):  Default: 30.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CloudStatusHistoryResponse | HTTPValidationError
    """

    return sync_detailed(
        provider=provider,
        client=client,
        days=days,
    ).parsed


async def asyncio_detailed(
    provider: str,
    *,
    client: AuthenticatedClient,
    days: int | Unset = 30,
) -> Response[CloudStatusHistoryResponse | HTTPValidationError]:
    """Status history of a cloud provider

     Status changes of a built-in cloud provider over the last `days` days, newest first. `observed_at`
    is when SysChecks saw the change; `reported_at` is the vendor's first written update of its earliest
    open incident, when the status page exposes it.

    Args:
        provider (str):
        days (int | Unset):  Default: 30.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CloudStatusHistoryResponse | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        provider=provider,
        days=days,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    provider: str,
    *,
    client: AuthenticatedClient,
    days: int | Unset = 30,
) -> CloudStatusHistoryResponse | HTTPValidationError | None:
    """Status history of a cloud provider

     Status changes of a built-in cloud provider over the last `days` days, newest first. `observed_at`
    is when SysChecks saw the change; `reported_at` is the vendor's first written update of its earliest
    open incident, when the status page exposes it.

    Args:
        provider (str):
        days (int | Unset):  Default: 30.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CloudStatusHistoryResponse | HTTPValidationError
    """

    return (
        await asyncio_detailed(
            provider=provider,
            client=client,
            days=days,
        )
    ).parsed
