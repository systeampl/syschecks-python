import datetime
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.audit_log_list_response import AuditLogListResponse
from ...models.http_validation_error import HTTPValidationError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    org_id: int,
    *,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    action: None | str | Unset = UNSET,
    user_id: int | None | Unset = UNSET,
    resource_type: None | str | Unset = UNSET,
    from_date: datetime.datetime | None | Unset = UNSET,
    to_date: datetime.datetime | None | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["page"] = page

    params["per_page"] = per_page

    json_action: None | str | Unset
    if isinstance(action, Unset):
        json_action = UNSET
    else:
        json_action = action
    params["action"] = json_action

    json_user_id: int | None | Unset
    if isinstance(user_id, Unset):
        json_user_id = UNSET
    else:
        json_user_id = user_id
    params["user_id"] = json_user_id

    json_resource_type: None | str | Unset
    if isinstance(resource_type, Unset):
        json_resource_type = UNSET
    else:
        json_resource_type = resource_type
    params["resource_type"] = json_resource_type

    json_from_date: None | str | Unset
    if isinstance(from_date, Unset):
        json_from_date = UNSET
    elif isinstance(from_date, datetime.datetime):
        json_from_date = from_date.isoformat()
    else:
        json_from_date = from_date
    params["from_date"] = json_from_date

    json_to_date: None | str | Unset
    if isinstance(to_date, Unset):
        json_to_date = UNSET
    elif isinstance(to_date, datetime.datetime):
        json_to_date = to_date.isoformat()
    else:
        json_to_date = to_date
    params["to_date"] = json_to_date

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/organizations/{org_id}/audit-logs".format(
            org_id=quote(str(org_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AuditLogListResponse | HTTPValidationError | None:
    if response.status_code == 200:
        response_200 = AuditLogListResponse.from_dict(response.json())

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
) -> Response[AuditLogListResponse | HTTPValidationError]:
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
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    action: None | str | Unset = UNSET,
    user_id: int | None | Unset = UNSET,
    resource_type: None | str | Unset = UNSET,
    from_date: datetime.datetime | None | Unset = UNSET,
    to_date: datetime.datetime | None | Unset = UNSET,
) -> Response[AuditLogListResponse | HTTPValidationError]:
    r"""Get Organization Audit Logs

     Get audit logs for an organization.
    Requires ADMIN access.

    Filters:
    - action: Filter by action type (e.g., \"check.create\")
    - user_id: Filter by user who performed the action
    - resource_type: Filter by resource type (e.g., \"check\", \"project\")
    - from_date/to_date: Filter by date range

    Args:
        org_id (int):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        action (None | str | Unset):
        user_id (int | None | Unset):
        resource_type (None | str | Unset):
        from_date (datetime.datetime | None | Unset):
        to_date (datetime.datetime | None | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AuditLogListResponse | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        page=page,
        per_page=per_page,
        action=action,
        user_id=user_id,
        resource_type=resource_type,
        from_date=from_date,
        to_date=to_date,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: int,
    *,
    client: AuthenticatedClient,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    action: None | str | Unset = UNSET,
    user_id: int | None | Unset = UNSET,
    resource_type: None | str | Unset = UNSET,
    from_date: datetime.datetime | None | Unset = UNSET,
    to_date: datetime.datetime | None | Unset = UNSET,
) -> AuditLogListResponse | HTTPValidationError | None:
    r"""Get Organization Audit Logs

     Get audit logs for an organization.
    Requires ADMIN access.

    Filters:
    - action: Filter by action type (e.g., \"check.create\")
    - user_id: Filter by user who performed the action
    - resource_type: Filter by resource type (e.g., \"check\", \"project\")
    - from_date/to_date: Filter by date range

    Args:
        org_id (int):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        action (None | str | Unset):
        user_id (int | None | Unset):
        resource_type (None | str | Unset):
        from_date (datetime.datetime | None | Unset):
        to_date (datetime.datetime | None | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AuditLogListResponse | HTTPValidationError
    """

    return sync_detailed(
        org_id=org_id,
        client=client,
        page=page,
        per_page=per_page,
        action=action,
        user_id=user_id,
        resource_type=resource_type,
        from_date=from_date,
        to_date=to_date,
    ).parsed


async def asyncio_detailed(
    org_id: int,
    *,
    client: AuthenticatedClient,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    action: None | str | Unset = UNSET,
    user_id: int | None | Unset = UNSET,
    resource_type: None | str | Unset = UNSET,
    from_date: datetime.datetime | None | Unset = UNSET,
    to_date: datetime.datetime | None | Unset = UNSET,
) -> Response[AuditLogListResponse | HTTPValidationError]:
    r"""Get Organization Audit Logs

     Get audit logs for an organization.
    Requires ADMIN access.

    Filters:
    - action: Filter by action type (e.g., \"check.create\")
    - user_id: Filter by user who performed the action
    - resource_type: Filter by resource type (e.g., \"check\", \"project\")
    - from_date/to_date: Filter by date range

    Args:
        org_id (int):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        action (None | str | Unset):
        user_id (int | None | Unset):
        resource_type (None | str | Unset):
        from_date (datetime.datetime | None | Unset):
        to_date (datetime.datetime | None | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AuditLogListResponse | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        page=page,
        per_page=per_page,
        action=action,
        user_id=user_id,
        resource_type=resource_type,
        from_date=from_date,
        to_date=to_date,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: int,
    *,
    client: AuthenticatedClient,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    action: None | str | Unset = UNSET,
    user_id: int | None | Unset = UNSET,
    resource_type: None | str | Unset = UNSET,
    from_date: datetime.datetime | None | Unset = UNSET,
    to_date: datetime.datetime | None | Unset = UNSET,
) -> AuditLogListResponse | HTTPValidationError | None:
    r"""Get Organization Audit Logs

     Get audit logs for an organization.
    Requires ADMIN access.

    Filters:
    - action: Filter by action type (e.g., \"check.create\")
    - user_id: Filter by user who performed the action
    - resource_type: Filter by resource type (e.g., \"check\", \"project\")
    - from_date/to_date: Filter by date range

    Args:
        org_id (int):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        action (None | str | Unset):
        user_id (int | None | Unset):
        resource_type (None | str | Unset):
        from_date (datetime.datetime | None | Unset):
        to_date (datetime.datetime | None | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AuditLogListResponse | HTTPValidationError
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            client=client,
            page=page,
            per_page=per_page,
            action=action,
            user_id=user_id,
            resource_type=resource_type,
            from_date=from_date,
            to_date=to_date,
        )
    ).parsed
