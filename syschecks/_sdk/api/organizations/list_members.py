from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.membership_with_user_response import MembershipWithUserResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    org_id: int,
    *,
    include_pending: bool | Unset = False,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["include_pending"] = include_pending

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/organizations/{org_id}/members".format(
            org_id=quote(str(org_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> HTTPValidationError | list[MembershipWithUserResponse] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = MembershipWithUserResponse.from_dict(
                response_200_item_data
            )

            response_200.append(response_200_item)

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
) -> Response[HTTPValidationError | list[MembershipWithUserResponse]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org_id: int,
    *,
    client: AuthenticatedClient,
    include_pending: bool | Unset = False,
) -> Response[HTTPValidationError | list[MembershipWithUserResponse]]:
    """List Members

     List all members of an organization.

    Args:
        org_id (int):
        include_pending (bool | Unset): Include pending invitations Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | list[MembershipWithUserResponse]]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        include_pending=include_pending,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: int,
    *,
    client: AuthenticatedClient,
    include_pending: bool | Unset = False,
) -> HTTPValidationError | list[MembershipWithUserResponse] | None:
    """List Members

     List all members of an organization.

    Args:
        org_id (int):
        include_pending (bool | Unset): Include pending invitations Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | list[MembershipWithUserResponse]
    """

    return sync_detailed(
        org_id=org_id,
        client=client,
        include_pending=include_pending,
    ).parsed


async def asyncio_detailed(
    org_id: int,
    *,
    client: AuthenticatedClient,
    include_pending: bool | Unset = False,
) -> Response[HTTPValidationError | list[MembershipWithUserResponse]]:
    """List Members

     List all members of an organization.

    Args:
        org_id (int):
        include_pending (bool | Unset): Include pending invitations Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | list[MembershipWithUserResponse]]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        include_pending=include_pending,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: int,
    *,
    client: AuthenticatedClient,
    include_pending: bool | Unset = False,
) -> HTTPValidationError | list[MembershipWithUserResponse] | None:
    """List Members

     List all members of an organization.

    Args:
        org_id (int):
        include_pending (bool | Unset): Include pending invitations Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | list[MembershipWithUserResponse]
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            client=client,
            include_pending=include_pending,
        )
    ).parsed
