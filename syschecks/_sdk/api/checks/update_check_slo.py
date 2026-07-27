from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.slo_response import SLOResponse
from ...models.slo_update import SLOUpdate
from ...types import Response


def _get_kwargs(
    check_id: int,
    slo_id: int,
    *,
    body: SLOUpdate,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/checks/{check_id}/slo/{slo_id}".format(
            check_id=quote(str(check_id), safe=""),
            slo_id=quote(str(slo_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> HTTPValidationError | SLOResponse | None:
    if response.status_code == 200:
        response_200 = SLOResponse.from_dict(response.json())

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
) -> Response[HTTPValidationError | SLOResponse]:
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
    body: SLOUpdate,
) -> Response[HTTPValidationError | SLOResponse]:
    """Update SLO configuration

     Updates SLO settings. Only fields provided will be changed.

    Args:
        check_id (int):
        slo_id (int):
        body (SLOUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | SLOResponse]
    """

    kwargs = _get_kwargs(
        check_id=check_id,
        slo_id=slo_id,
        body=body,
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
    body: SLOUpdate,
) -> HTTPValidationError | SLOResponse | None:
    """Update SLO configuration

     Updates SLO settings. Only fields provided will be changed.

    Args:
        check_id (int):
        slo_id (int):
        body (SLOUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | SLOResponse
    """

    return sync_detailed(
        check_id=check_id,
        slo_id=slo_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    check_id: int,
    slo_id: int,
    *,
    client: AuthenticatedClient,
    body: SLOUpdate,
) -> Response[HTTPValidationError | SLOResponse]:
    """Update SLO configuration

     Updates SLO settings. Only fields provided will be changed.

    Args:
        check_id (int):
        slo_id (int):
        body (SLOUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | SLOResponse]
    """

    kwargs = _get_kwargs(
        check_id=check_id,
        slo_id=slo_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    check_id: int,
    slo_id: int,
    *,
    client: AuthenticatedClient,
    body: SLOUpdate,
) -> HTTPValidationError | SLOResponse | None:
    """Update SLO configuration

     Updates SLO settings. Only fields provided will be changed.

    Args:
        check_id (int):
        slo_id (int):
        body (SLOUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | SLOResponse
    """

    return (
        await asyncio_detailed(
            check_id=check_id,
            slo_id=slo_id,
            client=client,
            body=body,
        )
    ).parsed
