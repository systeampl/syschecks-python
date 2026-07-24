from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.project_membership_response import ProjectMembershipResponse
from ...types import Response


def _get_kwargs(
    org_id: int,
    project_id: int,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/organizations/{org_id}/projects/{project_id}/members".format(
            org_id=quote(str(org_id), safe=""),
            project_id=quote(str(project_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> HTTPValidationError | list[ProjectMembershipResponse] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = ProjectMembershipResponse.from_dict(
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
) -> Response[HTTPValidationError | list[ProjectMembershipResponse]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org_id: int,
    project_id: int,
    *,
    client: AuthenticatedClient,
) -> Response[HTTPValidationError | list[ProjectMembershipResponse]]:
    """List Project Members

     List all members of a project. Requires VIEWER access to organization.

    Args:
        org_id (int):
        project_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | list[ProjectMembershipResponse]]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        project_id=project_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: int,
    project_id: int,
    *,
    client: AuthenticatedClient,
) -> HTTPValidationError | list[ProjectMembershipResponse] | None:
    """List Project Members

     List all members of a project. Requires VIEWER access to organization.

    Args:
        org_id (int):
        project_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | list[ProjectMembershipResponse]
    """

    return sync_detailed(
        org_id=org_id,
        project_id=project_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    org_id: int,
    project_id: int,
    *,
    client: AuthenticatedClient,
) -> Response[HTTPValidationError | list[ProjectMembershipResponse]]:
    """List Project Members

     List all members of a project. Requires VIEWER access to organization.

    Args:
        org_id (int):
        project_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | list[ProjectMembershipResponse]]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        project_id=project_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: int,
    project_id: int,
    *,
    client: AuthenticatedClient,
) -> HTTPValidationError | list[ProjectMembershipResponse] | None:
    """List Project Members

     List all members of a project. Requires VIEWER access to organization.

    Args:
        org_id (int):
        project_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | list[ProjectMembershipResponse]
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            project_id=project_id,
            client=client,
        )
    ).parsed
