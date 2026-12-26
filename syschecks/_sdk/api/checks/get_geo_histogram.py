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
    locations: None | str | Unset = UNSET,
    period: str | Unset = "24h",
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_locations: None | str | Unset
    if isinstance(locations, Unset):
        json_locations = UNSET
    else:
        json_locations = locations
    params["locations"] = json_locations

    params["period"] = period

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/checks/{check_id}/geo-histogram".format(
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
    locations: None | str | Unset = UNSET,
    period: str | Unset = "24h",
) -> Response[Any | HTTPValidationError]:
    """Get response time histogram for geo locations

     Returns response time distribution histogram for specified geo agent locations.

    Args:
        check_id (int):
        locations (None | str | Unset):
        period (str | Unset):  Default: '24h'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        check_id=check_id,
        locations=locations,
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
    locations: None | str | Unset = UNSET,
    period: str | Unset = "24h",
) -> Any | HTTPValidationError | None:
    """Get response time histogram for geo locations

     Returns response time distribution histogram for specified geo agent locations.

    Args:
        check_id (int):
        locations (None | str | Unset):
        period (str | Unset):  Default: '24h'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | HTTPValidationError
    """

    return sync_detailed(
        check_id=check_id,
        client=client,
        locations=locations,
        period=period,
    ).parsed


async def asyncio_detailed(
    check_id: int,
    *,
    client: AuthenticatedClient,
    locations: None | str | Unset = UNSET,
    period: str | Unset = "24h",
) -> Response[Any | HTTPValidationError]:
    """Get response time histogram for geo locations

     Returns response time distribution histogram for specified geo agent locations.

    Args:
        check_id (int):
        locations (None | str | Unset):
        period (str | Unset):  Default: '24h'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        check_id=check_id,
        locations=locations,
        period=period,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    check_id: int,
    *,
    client: AuthenticatedClient,
    locations: None | str | Unset = UNSET,
    period: str | Unset = "24h",
) -> Any | HTTPValidationError | None:
    """Get response time histogram for geo locations

     Returns response time distribution histogram for specified geo agent locations.

    Args:
        check_id (int):
        locations (None | str | Unset):
        period (str | Unset):  Default: '24h'.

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
            locations=locations,
            period=period,
        )
    ).parsed
