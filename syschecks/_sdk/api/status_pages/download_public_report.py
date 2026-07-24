from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    slug: str,
    *,
    format_: str | Unset = "csv",
    period: str | Unset = "30d",
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["format"] = format_

    params["period"] = period

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/status-pages/public/{slug}/report".format(
            slug=quote(str(slug), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | HTTPValidationError | None:
    if response.status_code == 200:
        response_200 = response.json()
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
    slug: str,
    *,
    client: AuthenticatedClient | Client,
    format_: str | Unset = "csv",
    period: str | Unset = "30d",
) -> Response[Any | HTTPValidationError]:
    """Download Public Report

     Download a public status page report (CSV or JSON only).

    Args:
        slug (str):
        format_ (str | Unset):  Default: 'csv'.
        period (str | Unset):  Default: '30d'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        slug=slug,
        format_=format_,
        period=period,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    slug: str,
    *,
    client: AuthenticatedClient | Client,
    format_: str | Unset = "csv",
    period: str | Unset = "30d",
) -> Any | HTTPValidationError | None:
    """Download Public Report

     Download a public status page report (CSV or JSON only).

    Args:
        slug (str):
        format_ (str | Unset):  Default: 'csv'.
        period (str | Unset):  Default: '30d'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | HTTPValidationError
    """

    return sync_detailed(
        slug=slug,
        client=client,
        format_=format_,
        period=period,
    ).parsed


async def asyncio_detailed(
    slug: str,
    *,
    client: AuthenticatedClient | Client,
    format_: str | Unset = "csv",
    period: str | Unset = "30d",
) -> Response[Any | HTTPValidationError]:
    """Download Public Report

     Download a public status page report (CSV or JSON only).

    Args:
        slug (str):
        format_ (str | Unset):  Default: 'csv'.
        period (str | Unset):  Default: '30d'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        slug=slug,
        format_=format_,
        period=period,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    slug: str,
    *,
    client: AuthenticatedClient | Client,
    format_: str | Unset = "csv",
    period: str | Unset = "30d",
) -> Any | HTTPValidationError | None:
    """Download Public Report

     Download a public status page report (CSV or JSON only).

    Args:
        slug (str):
        format_ (str | Unset):  Default: 'csv'.
        period (str | Unset):  Default: '30d'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | HTTPValidationError
    """

    return (
        await asyncio_detailed(
            slug=slug,
            client=client,
            format_=format_,
            period=period,
        )
    ).parsed
