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
    org_id: int,
    *,
    status: None | str | Unset = UNSET,
    assignee_user_id: int | None | Unset = UNSET,
    priority: None | str | Unset = UNSET,
    postmortem_id: int | None | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_status: None | str | Unset
    if isinstance(status, Unset):
        json_status = UNSET
    else:
        json_status = status
    params["status"] = json_status

    json_assignee_user_id: int | None | Unset
    if isinstance(assignee_user_id, Unset):
        json_assignee_user_id = UNSET
    else:
        json_assignee_user_id = assignee_user_id
    params["assignee_user_id"] = json_assignee_user_id

    json_priority: None | str | Unset
    if isinstance(priority, Unset):
        json_priority = UNSET
    else:
        json_priority = priority
    params["priority"] = json_priority

    json_postmortem_id: int | None | Unset
    if isinstance(postmortem_id, Unset):
        json_postmortem_id = UNSET
    else:
        json_postmortem_id = postmortem_id
    params["postmortem_id"] = json_postmortem_id

    params["page"] = page

    params["per_page"] = per_page

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/organizations/{org_id}/action-items".format(
            org_id=quote(str(org_id), safe=""),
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
    org_id: int,
    *,
    client: AuthenticatedClient,
    status: None | str | Unset = UNSET,
    assignee_user_id: int | None | Unset = UNSET,
    priority: None | str | Unset = UNSET,
    postmortem_id: int | None | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
) -> Response[Any | HTTPValidationError]:
    """List Action Items

     List action items for an organization with optional filters.

    Args:
        org_id (int):
        status (None | str | Unset):
        assignee_user_id (int | None | Unset):
        priority (None | str | Unset):
        postmortem_id (int | None | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        status=status,
        assignee_user_id=assignee_user_id,
        priority=priority,
        postmortem_id=postmortem_id,
        page=page,
        per_page=per_page,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: int,
    *,
    client: AuthenticatedClient,
    status: None | str | Unset = UNSET,
    assignee_user_id: int | None | Unset = UNSET,
    priority: None | str | Unset = UNSET,
    postmortem_id: int | None | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
) -> Any | HTTPValidationError | None:
    """List Action Items

     List action items for an organization with optional filters.

    Args:
        org_id (int):
        status (None | str | Unset):
        assignee_user_id (int | None | Unset):
        priority (None | str | Unset):
        postmortem_id (int | None | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | HTTPValidationError
    """

    return sync_detailed(
        org_id=org_id,
        client=client,
        status=status,
        assignee_user_id=assignee_user_id,
        priority=priority,
        postmortem_id=postmortem_id,
        page=page,
        per_page=per_page,
    ).parsed


async def asyncio_detailed(
    org_id: int,
    *,
    client: AuthenticatedClient,
    status: None | str | Unset = UNSET,
    assignee_user_id: int | None | Unset = UNSET,
    priority: None | str | Unset = UNSET,
    postmortem_id: int | None | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
) -> Response[Any | HTTPValidationError]:
    """List Action Items

     List action items for an organization with optional filters.

    Args:
        org_id (int):
        status (None | str | Unset):
        assignee_user_id (int | None | Unset):
        priority (None | str | Unset):
        postmortem_id (int | None | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        status=status,
        assignee_user_id=assignee_user_id,
        priority=priority,
        postmortem_id=postmortem_id,
        page=page,
        per_page=per_page,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: int,
    *,
    client: AuthenticatedClient,
    status: None | str | Unset = UNSET,
    assignee_user_id: int | None | Unset = UNSET,
    priority: None | str | Unset = UNSET,
    postmortem_id: int | None | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
) -> Any | HTTPValidationError | None:
    """List Action Items

     List action items for an organization with optional filters.

    Args:
        org_id (int):
        status (None | str | Unset):
        assignee_user_id (int | None | Unset):
        priority (None | str | Unset):
        postmortem_id (int | None | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | HTTPValidationError
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            client=client,
            status=status,
            assignee_user_id=assignee_user_id,
            priority=priority,
            postmortem_id=postmortem_id,
            page=page,
            per_page=per_page,
        )
    ).parsed
