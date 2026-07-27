from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.oncall_schedule_response import OncallScheduleResponse
from ...types import Response


def _get_kwargs(
    org_id: int,
    schedule_id: int,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/organizations/{org_id}/oncall-schedules/{schedule_id}".format(
            org_id=quote(str(org_id), safe=""),
            schedule_id=quote(str(schedule_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> HTTPValidationError | OncallScheduleResponse | None:
    if response.status_code == 200:
        response_200 = OncallScheduleResponse.from_dict(response.json())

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
) -> Response[HTTPValidationError | OncallScheduleResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org_id: int,
    schedule_id: int,
    *,
    client: AuthenticatedClient,
) -> Response[HTTPValidationError | OncallScheduleResponse]:
    """Get Schedule

    Args:
        org_id (int):
        schedule_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | OncallScheduleResponse]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        schedule_id=schedule_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: int,
    schedule_id: int,
    *,
    client: AuthenticatedClient,
) -> HTTPValidationError | OncallScheduleResponse | None:
    """Get Schedule

    Args:
        org_id (int):
        schedule_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | OncallScheduleResponse
    """

    return sync_detailed(
        org_id=org_id,
        schedule_id=schedule_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    org_id: int,
    schedule_id: int,
    *,
    client: AuthenticatedClient,
) -> Response[HTTPValidationError | OncallScheduleResponse]:
    """Get Schedule

    Args:
        org_id (int):
        schedule_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | OncallScheduleResponse]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        schedule_id=schedule_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: int,
    schedule_id: int,
    *,
    client: AuthenticatedClient,
) -> HTTPValidationError | OncallScheduleResponse | None:
    """Get Schedule

    Args:
        org_id (int):
        schedule_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | OncallScheduleResponse
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            schedule_id=schedule_id,
            client=client,
        )
    ).parsed
