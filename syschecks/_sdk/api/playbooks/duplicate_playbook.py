from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.playbook_response import PlaybookResponse
from ...types import Response


def _get_kwargs(
    org_id: int,
    playbook_id: int,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/organizations/{org_id}/playbooks/{playbook_id}/duplicate".format(
            org_id=quote(str(org_id), safe=""),
            playbook_id=quote(str(playbook_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> HTTPValidationError | PlaybookResponse | None:
    if response.status_code == 201:
        response_201 = PlaybookResponse.from_dict(response.json())

        return response_201

    if response.status_code == 422:
        response_422 = HTTPValidationError.from_dict(response.json())

        return response_422

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[HTTPValidationError | PlaybookResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org_id: int,
    playbook_id: int,
    *,
    client: AuthenticatedClient,
) -> Response[HTTPValidationError | PlaybookResponse]:
    """Duplicate Playbook

    Args:
        org_id (int):
        playbook_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | PlaybookResponse]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        playbook_id=playbook_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: int,
    playbook_id: int,
    *,
    client: AuthenticatedClient,
) -> HTTPValidationError | PlaybookResponse | None:
    """Duplicate Playbook

    Args:
        org_id (int):
        playbook_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | PlaybookResponse
    """

    return sync_detailed(
        org_id=org_id,
        playbook_id=playbook_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    org_id: int,
    playbook_id: int,
    *,
    client: AuthenticatedClient,
) -> Response[HTTPValidationError | PlaybookResponse]:
    """Duplicate Playbook

    Args:
        org_id (int):
        playbook_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | PlaybookResponse]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        playbook_id=playbook_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: int,
    playbook_id: int,
    *,
    client: AuthenticatedClient,
) -> HTTPValidationError | PlaybookResponse | None:
    """Duplicate Playbook

    Args:
        org_id (int):
        playbook_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | PlaybookResponse
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            playbook_id=playbook_id,
            client=client,
        )
    ).parsed
