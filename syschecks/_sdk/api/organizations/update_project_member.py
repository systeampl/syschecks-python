from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.project_membership_response import ProjectMembershipResponse
from ...models.project_membership_update import ProjectMembershipUpdate
from ...types import Response


def _get_kwargs(
    org_id: int,
    project_id: int,
    user_id: int,
    *,
    body: ProjectMembershipUpdate,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/organizations/{org_id}/projects/{project_id}/members/{user_id}".format(
            org_id=quote(str(org_id), safe=""),
            project_id=quote(str(project_id), safe=""),
            user_id=quote(str(user_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> HTTPValidationError | ProjectMembershipResponse | None:
    if response.status_code == 200:
        response_200 = ProjectMembershipResponse.from_dict(response.json())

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
) -> Response[HTTPValidationError | ProjectMembershipResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org_id: int,
    project_id: int,
    user_id: int,
    *,
    client: AuthenticatedClient,
    body: ProjectMembershipUpdate,
) -> Response[HTTPValidationError | ProjectMembershipResponse]:
    """Update Project Member

     Update a project member's role. Requires ADMIN access to organization.

    Args:
        org_id (int):
        project_id (int):
        user_id (int):
        body (ProjectMembershipUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | ProjectMembershipResponse]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        project_id=project_id,
        user_id=user_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: int,
    project_id: int,
    user_id: int,
    *,
    client: AuthenticatedClient,
    body: ProjectMembershipUpdate,
) -> HTTPValidationError | ProjectMembershipResponse | None:
    """Update Project Member

     Update a project member's role. Requires ADMIN access to organization.

    Args:
        org_id (int):
        project_id (int):
        user_id (int):
        body (ProjectMembershipUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | ProjectMembershipResponse
    """

    return sync_detailed(
        org_id=org_id,
        project_id=project_id,
        user_id=user_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    org_id: int,
    project_id: int,
    user_id: int,
    *,
    client: AuthenticatedClient,
    body: ProjectMembershipUpdate,
) -> Response[HTTPValidationError | ProjectMembershipResponse]:
    """Update Project Member

     Update a project member's role. Requires ADMIN access to organization.

    Args:
        org_id (int):
        project_id (int):
        user_id (int):
        body (ProjectMembershipUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | ProjectMembershipResponse]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        project_id=project_id,
        user_id=user_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: int,
    project_id: int,
    user_id: int,
    *,
    client: AuthenticatedClient,
    body: ProjectMembershipUpdate,
) -> HTTPValidationError | ProjectMembershipResponse | None:
    """Update Project Member

     Update a project member's role. Requires ADMIN access to organization.

    Args:
        org_id (int):
        project_id (int):
        user_id (int):
        body (ProjectMembershipUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | ProjectMembershipResponse
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            project_id=project_id,
            user_id=user_id,
            client=client,
            body=body,
        )
    ).parsed
