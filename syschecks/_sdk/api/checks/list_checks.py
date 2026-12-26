from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.check_response import CheckResponse
from ...models.http_validation_error import HTTPValidationError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    status: bool | None | Unset = UNSET,
    sort_by: None | str | Unset = "created_at",
    order: None | str | Unset = "asc",
    user_id: int | None | Unset = UNSET,
    org_id: int | None | Unset = UNSET,
    org_ids: None | str | Unset = UNSET,
    project_id: int | None | Unset = UNSET,
    limit: int | Unset = 100,
    offset: int | Unset = 0,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_status: bool | None | Unset
    if isinstance(status, Unset):
        json_status = UNSET
    else:
        json_status = status
    params["status"] = json_status

    json_sort_by: None | str | Unset
    if isinstance(sort_by, Unset):
        json_sort_by = UNSET
    else:
        json_sort_by = sort_by
    params["sort_by"] = json_sort_by

    json_order: None | str | Unset
    if isinstance(order, Unset):
        json_order = UNSET
    else:
        json_order = order
    params["order"] = json_order

    json_user_id: int | None | Unset
    if isinstance(user_id, Unset):
        json_user_id = UNSET
    else:
        json_user_id = user_id
    params["user_id"] = json_user_id

    json_org_id: int | None | Unset
    if isinstance(org_id, Unset):
        json_org_id = UNSET
    else:
        json_org_id = org_id
    params["org_id"] = json_org_id

    json_org_ids: None | str | Unset
    if isinstance(org_ids, Unset):
        json_org_ids = UNSET
    else:
        json_org_ids = org_ids
    params["org_ids"] = json_org_ids

    json_project_id: int | None | Unset
    if isinstance(project_id, Unset):
        json_project_id = UNSET
    else:
        json_project_id = project_id
    params["project_id"] = json_project_id

    params["limit"] = limit

    params["offset"] = offset

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/checks/",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> HTTPValidationError | list[CheckResponse] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = CheckResponse.from_dict(response_200_item_data)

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
) -> Response[HTTPValidationError | list[CheckResponse]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    status: bool | None | Unset = UNSET,
    sort_by: None | str | Unset = "created_at",
    order: None | str | Unset = "asc",
    user_id: int | None | Unset = UNSET,
    org_id: int | None | Unset = UNSET,
    org_ids: None | str | Unset = UNSET,
    project_id: int | None | Unset = UNSET,
    limit: int | Unset = 100,
    offset: int | Unset = 0,
) -> Response[HTTPValidationError | list[CheckResponse]]:
    """List all checks

     Retrieves a list of all checks. Superadmins and Admins can see all checks, while regular users only
    see their own checks. Supports filtering by status, organization and sorting.

    Args:
        status (bool | None | Unset):
        sort_by (None | str | Unset):  Default: 'created_at'.
        order (None | str | Unset):  Default: 'asc'.
        user_id (int | None | Unset):
        org_id (int | None | Unset):
        org_ids (None | str | Unset):
        project_id (int | None | Unset):
        limit (int | Unset):  Default: 100.
        offset (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | list[CheckResponse]]
    """

    kwargs = _get_kwargs(
        status=status,
        sort_by=sort_by,
        order=order,
        user_id=user_id,
        org_id=org_id,
        org_ids=org_ids,
        project_id=project_id,
        limit=limit,
        offset=offset,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    status: bool | None | Unset = UNSET,
    sort_by: None | str | Unset = "created_at",
    order: None | str | Unset = "asc",
    user_id: int | None | Unset = UNSET,
    org_id: int | None | Unset = UNSET,
    org_ids: None | str | Unset = UNSET,
    project_id: int | None | Unset = UNSET,
    limit: int | Unset = 100,
    offset: int | Unset = 0,
) -> HTTPValidationError | list[CheckResponse] | None:
    """List all checks

     Retrieves a list of all checks. Superadmins and Admins can see all checks, while regular users only
    see their own checks. Supports filtering by status, organization and sorting.

    Args:
        status (bool | None | Unset):
        sort_by (None | str | Unset):  Default: 'created_at'.
        order (None | str | Unset):  Default: 'asc'.
        user_id (int | None | Unset):
        org_id (int | None | Unset):
        org_ids (None | str | Unset):
        project_id (int | None | Unset):
        limit (int | Unset):  Default: 100.
        offset (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | list[CheckResponse]
    """

    return sync_detailed(
        client=client,
        status=status,
        sort_by=sort_by,
        order=order,
        user_id=user_id,
        org_id=org_id,
        org_ids=org_ids,
        project_id=project_id,
        limit=limit,
        offset=offset,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    status: bool | None | Unset = UNSET,
    sort_by: None | str | Unset = "created_at",
    order: None | str | Unset = "asc",
    user_id: int | None | Unset = UNSET,
    org_id: int | None | Unset = UNSET,
    org_ids: None | str | Unset = UNSET,
    project_id: int | None | Unset = UNSET,
    limit: int | Unset = 100,
    offset: int | Unset = 0,
) -> Response[HTTPValidationError | list[CheckResponse]]:
    """List all checks

     Retrieves a list of all checks. Superadmins and Admins can see all checks, while regular users only
    see their own checks. Supports filtering by status, organization and sorting.

    Args:
        status (bool | None | Unset):
        sort_by (None | str | Unset):  Default: 'created_at'.
        order (None | str | Unset):  Default: 'asc'.
        user_id (int | None | Unset):
        org_id (int | None | Unset):
        org_ids (None | str | Unset):
        project_id (int | None | Unset):
        limit (int | Unset):  Default: 100.
        offset (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | list[CheckResponse]]
    """

    kwargs = _get_kwargs(
        status=status,
        sort_by=sort_by,
        order=order,
        user_id=user_id,
        org_id=org_id,
        org_ids=org_ids,
        project_id=project_id,
        limit=limit,
        offset=offset,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    status: bool | None | Unset = UNSET,
    sort_by: None | str | Unset = "created_at",
    order: None | str | Unset = "asc",
    user_id: int | None | Unset = UNSET,
    org_id: int | None | Unset = UNSET,
    org_ids: None | str | Unset = UNSET,
    project_id: int | None | Unset = UNSET,
    limit: int | Unset = 100,
    offset: int | Unset = 0,
) -> HTTPValidationError | list[CheckResponse] | None:
    """List all checks

     Retrieves a list of all checks. Superadmins and Admins can see all checks, while regular users only
    see their own checks. Supports filtering by status, organization and sorting.

    Args:
        status (bool | None | Unset):
        sort_by (None | str | Unset):  Default: 'created_at'.
        order (None | str | Unset):  Default: 'asc'.
        user_id (int | None | Unset):
        org_id (int | None | Unset):
        org_ids (None | str | Unset):
        project_id (int | None | Unset):
        limit (int | Unset):  Default: 100.
        offset (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | list[CheckResponse]
    """

    return (
        await asyncio_detailed(
            client=client,
            status=status,
            sort_by=sort_by,
            order=order,
            user_id=user_id,
            org_id=org_id,
            org_ids=org_ids,
            project_id=project_id,
            limit=limit,
            offset=offset,
        )
    ).parsed
