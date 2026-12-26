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
    page_id: int,
    *,
    check_live: bool | Unset = False,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["check_live"] = check_live

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/status-pages/{page_id}/verify-domain".format(
            page_id=quote(str(page_id), safe=""),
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
    page_id: int,
    *,
    client: AuthenticatedClient,
    check_live: bool | Unset = False,
) -> Response[Any | HTTPValidationError]:
    """Verify Custom Domain

     Trigger domain verification for a status page. `?check_live=1` adds per-record `live`
    diagnostics (fresh, not served from the cache).

    Args:
        page_id (int):
        check_live (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        page_id=page_id,
        check_live=check_live,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    page_id: int,
    *,
    client: AuthenticatedClient,
    check_live: bool | Unset = False,
) -> Any | HTTPValidationError | None:
    """Verify Custom Domain

     Trigger domain verification for a status page. `?check_live=1` adds per-record `live`
    diagnostics (fresh, not served from the cache).

    Args:
        page_id (int):
        check_live (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | HTTPValidationError
    """

    return sync_detailed(
        page_id=page_id,
        client=client,
        check_live=check_live,
    ).parsed


async def asyncio_detailed(
    page_id: int,
    *,
    client: AuthenticatedClient,
    check_live: bool | Unset = False,
) -> Response[Any | HTTPValidationError]:
    """Verify Custom Domain

     Trigger domain verification for a status page. `?check_live=1` adds per-record `live`
    diagnostics (fresh, not served from the cache).

    Args:
        page_id (int):
        check_live (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        page_id=page_id,
        check_live=check_live,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    page_id: int,
    *,
    client: AuthenticatedClient,
    check_live: bool | Unset = False,
) -> Any | HTTPValidationError | None:
    """Verify Custom Domain

     Trigger domain verification for a status page. `?check_live=1` adds per-record `live`
    diagnostics (fresh, not served from the cache).

    Args:
        page_id (int):
        check_live (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | HTTPValidationError
    """

    return (
        await asyncio_detailed(
            page_id=page_id,
            client=client,
            check_live=check_live,
        )
    ).parsed
