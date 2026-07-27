from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.lifecycle_watch_response import LifecycleWatchResponse
from ...types import Response


def _get_kwargs(
    org_id: int,
    watch_id: int,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/organizations/{org_id}/lifecycle-watches/{watch_id}".format(
            org_id=quote(str(org_id), safe=""),
            watch_id=quote(str(watch_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> HTTPValidationError | LifecycleWatchResponse | None:
    if response.status_code == 200:
        response_200 = LifecycleWatchResponse.from_dict(response.json())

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
) -> Response[HTTPValidationError | LifecycleWatchResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org_id: int,
    watch_id: int,
    *,
    client: AuthenticatedClient,
) -> Response[HTTPValidationError | LifecycleWatchResponse]:
    """Get a single lifecycle watch by id

     The read-by-id an IaC provider needs to refresh resource state.

    Args:
        org_id (int):
        watch_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | LifecycleWatchResponse]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        watch_id=watch_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: int,
    watch_id: int,
    *,
    client: AuthenticatedClient,
) -> HTTPValidationError | LifecycleWatchResponse | None:
    """Get a single lifecycle watch by id

     The read-by-id an IaC provider needs to refresh resource state.

    Args:
        org_id (int):
        watch_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | LifecycleWatchResponse
    """

    return sync_detailed(
        org_id=org_id,
        watch_id=watch_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    org_id: int,
    watch_id: int,
    *,
    client: AuthenticatedClient,
) -> Response[HTTPValidationError | LifecycleWatchResponse]:
    """Get a single lifecycle watch by id

     The read-by-id an IaC provider needs to refresh resource state.

    Args:
        org_id (int):
        watch_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | LifecycleWatchResponse]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        watch_id=watch_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: int,
    watch_id: int,
    *,
    client: AuthenticatedClient,
) -> HTTPValidationError | LifecycleWatchResponse | None:
    """Get a single lifecycle watch by id

     The read-by-id an IaC provider needs to refresh resource state.

    Args:
        org_id (int):
        watch_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | LifecycleWatchResponse
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            watch_id=watch_id,
            client=client,
        )
    ).parsed
