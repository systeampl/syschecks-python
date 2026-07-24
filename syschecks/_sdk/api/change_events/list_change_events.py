import datetime
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    org_id: int,
    *,
    event_type: None | str | Unset = UNSET,
    service_name: None | str | Unset = UNSET,
    from_date: datetime.datetime | None | Unset = UNSET,
    to_date: datetime.datetime | None | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_event_type: None | str | Unset
    if isinstance(event_type, Unset):
        json_event_type = UNSET
    else:
        json_event_type = event_type
    params["event_type"] = json_event_type

    json_service_name: None | str | Unset
    if isinstance(service_name, Unset):
        json_service_name = UNSET
    else:
        json_service_name = service_name
    params["service_name"] = json_service_name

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

    params["page"] = page

    params["per_page"] = per_page

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/organizations/{org_id}/change-events".format(
            org_id=quote(str(org_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | HTTPValidationError | None:
    if response.status_code == 200:
        response_200 = response.json()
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
    event_type: None | str | Unset = UNSET,
    service_name: None | str | Unset = UNSET,
    from_date: datetime.datetime | None | Unset = UNSET,
    to_date: datetime.datetime | None | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
) -> Response[Any | HTTPValidationError]:
    """List Change Events

    Args:
        org_id (int):
        event_type (None | str | Unset):
        service_name (None | str | Unset):
        from_date (datetime.datetime | None | Unset):
        to_date (datetime.datetime | None | Unset):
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
        event_type=event_type,
        service_name=service_name,
        from_date=from_date,
        to_date=to_date,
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
    event_type: None | str | Unset = UNSET,
    service_name: None | str | Unset = UNSET,
    from_date: datetime.datetime | None | Unset = UNSET,
    to_date: datetime.datetime | None | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
) -> Any | HTTPValidationError | None:
    """List Change Events

    Args:
        org_id (int):
        event_type (None | str | Unset):
        service_name (None | str | Unset):
        from_date (datetime.datetime | None | Unset):
        to_date (datetime.datetime | None | Unset):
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
        event_type=event_type,
        service_name=service_name,
        from_date=from_date,
        to_date=to_date,
        page=page,
        per_page=per_page,
    ).parsed


async def asyncio_detailed(
    org_id: int,
    *,
    client: AuthenticatedClient,
    event_type: None | str | Unset = UNSET,
    service_name: None | str | Unset = UNSET,
    from_date: datetime.datetime | None | Unset = UNSET,
    to_date: datetime.datetime | None | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
) -> Response[Any | HTTPValidationError]:
    """List Change Events

    Args:
        org_id (int):
        event_type (None | str | Unset):
        service_name (None | str | Unset):
        from_date (datetime.datetime | None | Unset):
        to_date (datetime.datetime | None | Unset):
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
        event_type=event_type,
        service_name=service_name,
        from_date=from_date,
        to_date=to_date,
        page=page,
        per_page=per_page,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: int,
    *,
    client: AuthenticatedClient,
    event_type: None | str | Unset = UNSET,
    service_name: None | str | Unset = UNSET,
    from_date: datetime.datetime | None | Unset = UNSET,
    to_date: datetime.datetime | None | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
) -> Any | HTTPValidationError | None:
    """List Change Events

    Args:
        org_id (int):
        event_type (None | str | Unset):
        service_name (None | str | Unset):
        from_date (datetime.datetime | None | Unset):
        to_date (datetime.datetime | None | Unset):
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
            event_type=event_type,
            service_name=service_name,
            from_date=from_date,
            to_date=to_date,
            page=page,
            per_page=per_page,
        )
    ).parsed
