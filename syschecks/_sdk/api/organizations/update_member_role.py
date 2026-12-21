from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.membership_response import MembershipResponse
from ...models.membership_update import MembershipUpdate
from ...types import UNSET, Response, Unset


def _get_kwargs(
    org_id: int,
    user_id: int,
    *,
    body: MembershipUpdate,
    force: bool | Unset = False,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["force"] = force

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/organizations/{org_id}/members/{user_id}".format(
            org_id=quote(str(org_id), safe=""),
            user_id=quote(str(user_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> HTTPValidationError | MembershipResponse | None:
    if response.status_code == 200:
        response_200 = MembershipResponse.from_dict(response.json())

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
) -> Response[HTTPValidationError | MembershipResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org_id: int,
    user_id: int,
    *,
    client: AuthenticatedClient,
    body: MembershipUpdate,
    force: bool | Unset = False,
) -> Response[HTTPValidationError | MembershipResponse]:
    """Update Member Role

     Update a member's role in the organization.

    Args:
        org_id (int):
        user_id (int):
        force (bool | Unset): Superadmin only: demote the payer anyway (audited) Default: False.
        body (MembershipUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | MembershipResponse]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        user_id=user_id,
        body=body,
        force=force,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: int,
    user_id: int,
    *,
    client: AuthenticatedClient,
    body: MembershipUpdate,
    force: bool | Unset = False,
) -> HTTPValidationError | MembershipResponse | None:
    """Update Member Role

     Update a member's role in the organization.

    Args:
        org_id (int):
        user_id (int):
        force (bool | Unset): Superadmin only: demote the payer anyway (audited) Default: False.
        body (MembershipUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | MembershipResponse
    """

    return sync_detailed(
        org_id=org_id,
        user_id=user_id,
        client=client,
        body=body,
        force=force,
    ).parsed


async def asyncio_detailed(
    org_id: int,
    user_id: int,
    *,
    client: AuthenticatedClient,
    body: MembershipUpdate,
    force: bool | Unset = False,
) -> Response[HTTPValidationError | MembershipResponse]:
    """Update Member Role

     Update a member's role in the organization.

    Args:
        org_id (int):
        user_id (int):
        force (bool | Unset): Superadmin only: demote the payer anyway (audited) Default: False.
        body (MembershipUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | MembershipResponse]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        user_id=user_id,
        body=body,
        force=force,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: int,
    user_id: int,
    *,
    client: AuthenticatedClient,
    body: MembershipUpdate,
    force: bool | Unset = False,
) -> HTTPValidationError | MembershipResponse | None:
    """Update Member Role

     Update a member's role in the organization.

    Args:
        org_id (int):
        user_id (int):
        force (bool | Unset): Superadmin only: demote the payer anyway (audited) Default: False.
        body (MembershipUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | MembershipResponse
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            user_id=user_id,
            client=client,
            body=body,
            force=force,
        )
    ).parsed
