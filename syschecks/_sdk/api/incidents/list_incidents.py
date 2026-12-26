from http import HTTPStatus
from typing import Any

import httpx

from ...._files import json_or_bytes

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    period: str | Unset = "30d",
    status: None | str | Unset = UNSET,
    acknowledged: None | str | Unset = UNSET,
    search: None | str | Unset = UNSET,
    sort_key: None | str | Unset = UNSET,
    sort_dir: None | str | Unset = "desc",
    limit: int | Unset = 50,
    offset: int | Unset = 0,
    organization_id: int | None | Unset = UNSET,
    check_id: int | None | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["period"] = period

    json_status: None | str | Unset
    if isinstance(status, Unset):
        json_status = UNSET
    else:
        json_status = status
    params["status"] = json_status

    json_acknowledged: None | str | Unset
    if isinstance(acknowledged, Unset):
        json_acknowledged = UNSET
    else:
        json_acknowledged = acknowledged
    params["acknowledged"] = json_acknowledged

    json_search: None | str | Unset
    if isinstance(search, Unset):
        json_search = UNSET
    else:
        json_search = search
    params["search"] = json_search

    json_sort_key: None | str | Unset
    if isinstance(sort_key, Unset):
        json_sort_key = UNSET
    else:
        json_sort_key = sort_key
    params["sort_key"] = json_sort_key

    json_sort_dir: None | str | Unset
    if isinstance(sort_dir, Unset):
        json_sort_dir = UNSET
    else:
        json_sort_dir = sort_dir
    params["sort_dir"] = json_sort_dir

    params["limit"] = limit

    params["offset"] = offset

    json_organization_id: int | None | Unset
    if isinstance(organization_id, Unset):
        json_organization_id = UNSET
    else:
        json_organization_id = organization_id
    params["organization_id"] = json_organization_id

    json_check_id: int | None | Unset
    if isinstance(check_id, Unset):
        json_check_id = UNSET
    else:
        json_check_id = check_id
    params["check_id"] = json_check_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/incidents",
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
    *,
    client: AuthenticatedClient,
    period: str | Unset = "30d",
    status: None | str | Unset = UNSET,
    acknowledged: None | str | Unset = UNSET,
    search: None | str | Unset = UNSET,
    sort_key: None | str | Unset = UNSET,
    sort_dir: None | str | Unset = "desc",
    limit: int | Unset = 50,
    offset: int | Unset = 0,
    organization_id: int | None | Unset = UNSET,
    check_id: int | None | Unset = UNSET,
) -> Response[Any | HTTPValidationError]:
    """List incidents across all accessible checks

    Args:
        period (str | Unset):  Default: '30d'.
        status (None | str | Unset):
        acknowledged (None | str | Unset):
        search (None | str | Unset):
        sort_key (None | str | Unset):
        sort_dir (None | str | Unset):  Default: 'desc'.
        limit (int | Unset):  Default: 50.
        offset (int | Unset):  Default: 0.
        organization_id (int | None | Unset):
        check_id (int | None | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        period=period,
        status=status,
        acknowledged=acknowledged,
        search=search,
        sort_key=sort_key,
        sort_dir=sort_dir,
        limit=limit,
        offset=offset,
        organization_id=organization_id,
        check_id=check_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    period: str | Unset = "30d",
    status: None | str | Unset = UNSET,
    acknowledged: None | str | Unset = UNSET,
    search: None | str | Unset = UNSET,
    sort_key: None | str | Unset = UNSET,
    sort_dir: None | str | Unset = "desc",
    limit: int | Unset = 50,
    offset: int | Unset = 0,
    organization_id: int | None | Unset = UNSET,
    check_id: int | None | Unset = UNSET,
) -> Any | HTTPValidationError | None:
    """List incidents across all accessible checks

    Args:
        period (str | Unset):  Default: '30d'.
        status (None | str | Unset):
        acknowledged (None | str | Unset):
        search (None | str | Unset):
        sort_key (None | str | Unset):
        sort_dir (None | str | Unset):  Default: 'desc'.
        limit (int | Unset):  Default: 50.
        offset (int | Unset):  Default: 0.
        organization_id (int | None | Unset):
        check_id (int | None | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | HTTPValidationError
    """

    return sync_detailed(
        client=client,
        period=period,
        status=status,
        acknowledged=acknowledged,
        search=search,
        sort_key=sort_key,
        sort_dir=sort_dir,
        limit=limit,
        offset=offset,
        organization_id=organization_id,
        check_id=check_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    period: str | Unset = "30d",
    status: None | str | Unset = UNSET,
    acknowledged: None | str | Unset = UNSET,
    search: None | str | Unset = UNSET,
    sort_key: None | str | Unset = UNSET,
    sort_dir: None | str | Unset = "desc",
    limit: int | Unset = 50,
    offset: int | Unset = 0,
    organization_id: int | None | Unset = UNSET,
    check_id: int | None | Unset = UNSET,
) -> Response[Any | HTTPValidationError]:
    """List incidents across all accessible checks

    Args:
        period (str | Unset):  Default: '30d'.
        status (None | str | Unset):
        acknowledged (None | str | Unset):
        search (None | str | Unset):
        sort_key (None | str | Unset):
        sort_dir (None | str | Unset):  Default: 'desc'.
        limit (int | Unset):  Default: 50.
        offset (int | Unset):  Default: 0.
        organization_id (int | None | Unset):
        check_id (int | None | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        period=period,
        status=status,
        acknowledged=acknowledged,
        search=search,
        sort_key=sort_key,
        sort_dir=sort_dir,
        limit=limit,
        offset=offset,
        organization_id=organization_id,
        check_id=check_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    period: str | Unset = "30d",
    status: None | str | Unset = UNSET,
    acknowledged: None | str | Unset = UNSET,
    search: None | str | Unset = UNSET,
    sort_key: None | str | Unset = UNSET,
    sort_dir: None | str | Unset = "desc",
    limit: int | Unset = 50,
    offset: int | Unset = 0,
    organization_id: int | None | Unset = UNSET,
    check_id: int | None | Unset = UNSET,
) -> Any | HTTPValidationError | None:
    """List incidents across all accessible checks

    Args:
        period (str | Unset):  Default: '30d'.
        status (None | str | Unset):
        acknowledged (None | str | Unset):
        search (None | str | Unset):
        sort_key (None | str | Unset):
        sort_dir (None | str | Unset):  Default: 'desc'.
        limit (int | Unset):  Default: 50.
        offset (int | Unset):  Default: 0.
        organization_id (int | None | Unset):
        check_id (int | None | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | HTTPValidationError
    """

    return (
        await asyncio_detailed(
            client=client,
            period=period,
            status=status,
            acknowledged=acknowledged,
            search=search,
            sort_key=sort_key,
            sort_dir=sort_dir,
            limit=limit,
            offset=offset,
            organization_id=organization_id,
            check_id=check_id,
        )
    ).parsed
