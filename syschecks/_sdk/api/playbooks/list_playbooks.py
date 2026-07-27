from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.playbook_response import PlaybookResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    org_id: int,
    *,
    is_active: bool | None | Unset = UNSET,
    trigger_type: None | str | Unset = UNSET,
    service_id: int | None | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_is_active: bool | None | Unset
    if isinstance(is_active, Unset):
        json_is_active = UNSET
    else:
        json_is_active = is_active
    params["is_active"] = json_is_active

    json_trigger_type: None | str | Unset
    if isinstance(trigger_type, Unset):
        json_trigger_type = UNSET
    else:
        json_trigger_type = trigger_type
    params["trigger_type"] = json_trigger_type

    json_service_id: int | None | Unset
    if isinstance(service_id, Unset):
        json_service_id = UNSET
    else:
        json_service_id = service_id
    params["service_id"] = json_service_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/organizations/{org_id}/playbooks".format(
            org_id=quote(str(org_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> HTTPValidationError | list[PlaybookResponse] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = PlaybookResponse.from_dict(response_200_item_data)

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
) -> Response[HTTPValidationError | list[PlaybookResponse]]:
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
    is_active: bool | None | Unset = UNSET,
    trigger_type: None | str | Unset = UNSET,
    service_id: int | None | Unset = UNSET,
) -> Response[HTTPValidationError | list[PlaybookResponse]]:
    """List Playbooks

    Args:
        org_id (int):
        is_active (bool | None | Unset):
        trigger_type (None | str | Unset):
        service_id (int | None | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | list[PlaybookResponse]]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        is_active=is_active,
        trigger_type=trigger_type,
        service_id=service_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: int,
    *,
    client: AuthenticatedClient,
    is_active: bool | None | Unset = UNSET,
    trigger_type: None | str | Unset = UNSET,
    service_id: int | None | Unset = UNSET,
) -> HTTPValidationError | list[PlaybookResponse] | None:
    """List Playbooks

    Args:
        org_id (int):
        is_active (bool | None | Unset):
        trigger_type (None | str | Unset):
        service_id (int | None | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | list[PlaybookResponse]
    """

    return sync_detailed(
        org_id=org_id,
        client=client,
        is_active=is_active,
        trigger_type=trigger_type,
        service_id=service_id,
    ).parsed


async def asyncio_detailed(
    org_id: int,
    *,
    client: AuthenticatedClient,
    is_active: bool | None | Unset = UNSET,
    trigger_type: None | str | Unset = UNSET,
    service_id: int | None | Unset = UNSET,
) -> Response[HTTPValidationError | list[PlaybookResponse]]:
    """List Playbooks

    Args:
        org_id (int):
        is_active (bool | None | Unset):
        trigger_type (None | str | Unset):
        service_id (int | None | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | list[PlaybookResponse]]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        is_active=is_active,
        trigger_type=trigger_type,
        service_id=service_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: int,
    *,
    client: AuthenticatedClient,
    is_active: bool | None | Unset = UNSET,
    trigger_type: None | str | Unset = UNSET,
    service_id: int | None | Unset = UNSET,
) -> HTTPValidationError | list[PlaybookResponse] | None:
    """List Playbooks

    Args:
        org_id (int):
        is_active (bool | None | Unset):
        trigger_type (None | str | Unset):
        service_id (int | None | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | list[PlaybookResponse]
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            client=client,
            is_active=is_active,
            trigger_type=trigger_type,
            service_id=service_id,
        )
    ).parsed
