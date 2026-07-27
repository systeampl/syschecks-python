from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.slo_status_response import SLOStatusResponse
from ...types import Response


def _get_kwargs(
    check_id: int,
    slo_id: int,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/checks/{check_id}/slo/{slo_id}/refresh".format(
            check_id=quote(str(check_id), safe=""),
            slo_id=quote(str(slo_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> HTTPValidationError | SLOStatusResponse | None:
    if response.status_code == 200:
        response_200 = SLOStatusResponse.from_dict(response.json())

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
) -> Response[HTTPValidationError | SLOStatusResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    check_id: int,
    slo_id: int,
    *,
    client: AuthenticatedClient,
) -> Response[HTTPValidationError | SLOStatusResponse]:
    """Force SLO recomputation

     Triggers immediate recomputation of SLO metrics instead of waiting for the 5-minute cycle.

    Args:
        check_id (int):
        slo_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | SLOStatusResponse]
    """

    kwargs = _get_kwargs(
        check_id=check_id,
        slo_id=slo_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    check_id: int,
    slo_id: int,
    *,
    client: AuthenticatedClient,
) -> HTTPValidationError | SLOStatusResponse | None:
    """Force SLO recomputation

     Triggers immediate recomputation of SLO metrics instead of waiting for the 5-minute cycle.

    Args:
        check_id (int):
        slo_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | SLOStatusResponse
    """

    return sync_detailed(
        check_id=check_id,
        slo_id=slo_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    check_id: int,
    slo_id: int,
    *,
    client: AuthenticatedClient,
) -> Response[HTTPValidationError | SLOStatusResponse]:
    """Force SLO recomputation

     Triggers immediate recomputation of SLO metrics instead of waiting for the 5-minute cycle.

    Args:
        check_id (int):
        slo_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | SLOStatusResponse]
    """

    kwargs = _get_kwargs(
        check_id=check_id,
        slo_id=slo_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    check_id: int,
    slo_id: int,
    *,
    client: AuthenticatedClient,
) -> HTTPValidationError | SLOStatusResponse | None:
    """Force SLO recomputation

     Triggers immediate recomputation of SLO metrics instead of waiting for the 5-minute cycle.

    Args:
        check_id (int):
        slo_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | SLOStatusResponse
    """

    return (
        await asyncio_detailed(
            check_id=check_id,
            slo_id=slo_id,
            client=client,
        )
    ).parsed
