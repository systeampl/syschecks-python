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
    check_id: int,
    *,
    start_time: datetime.datetime,
    end_time: datetime.datetime,
    max_points: int | Unset = 200,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_start_time = start_time.isoformat()
    params["start_time"] = json_start_time

    json_end_time = end_time.isoformat()
    params["end_time"] = json_end_time

    params["max_points"] = max_points

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/checks/{check_id}/timeseries-range".format(
            check_id=quote(str(check_id), safe=""),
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
    check_id: int,
    *,
    client: AuthenticatedClient,
    start_time: datetime.datetime,
    end_time: datetime.datetime,
    max_points: int | Unset = 200,
) -> Response[Any | HTTPValidationError]:
    """Get check time-series data for a specific time range

     Retrieves time-bucketed response time data for a specific time range. Used for lazy-loading chart
    data on zoom/pan (Grafana-style).

    Args:
        check_id (int):
        start_time (datetime.datetime):
        end_time (datetime.datetime):
        max_points (int | Unset):  Default: 200.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        check_id=check_id,
        start_time=start_time,
        end_time=end_time,
        max_points=max_points,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    check_id: int,
    *,
    client: AuthenticatedClient,
    start_time: datetime.datetime,
    end_time: datetime.datetime,
    max_points: int | Unset = 200,
) -> Any | HTTPValidationError | None:
    """Get check time-series data for a specific time range

     Retrieves time-bucketed response time data for a specific time range. Used for lazy-loading chart
    data on zoom/pan (Grafana-style).

    Args:
        check_id (int):
        start_time (datetime.datetime):
        end_time (datetime.datetime):
        max_points (int | Unset):  Default: 200.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | HTTPValidationError
    """

    return sync_detailed(
        check_id=check_id,
        client=client,
        start_time=start_time,
        end_time=end_time,
        max_points=max_points,
    ).parsed


async def asyncio_detailed(
    check_id: int,
    *,
    client: AuthenticatedClient,
    start_time: datetime.datetime,
    end_time: datetime.datetime,
    max_points: int | Unset = 200,
) -> Response[Any | HTTPValidationError]:
    """Get check time-series data for a specific time range

     Retrieves time-bucketed response time data for a specific time range. Used for lazy-loading chart
    data on zoom/pan (Grafana-style).

    Args:
        check_id (int):
        start_time (datetime.datetime):
        end_time (datetime.datetime):
        max_points (int | Unset):  Default: 200.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        check_id=check_id,
        start_time=start_time,
        end_time=end_time,
        max_points=max_points,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    check_id: int,
    *,
    client: AuthenticatedClient,
    start_time: datetime.datetime,
    end_time: datetime.datetime,
    max_points: int | Unset = 200,
) -> Any | HTTPValidationError | None:
    """Get check time-series data for a specific time range

     Retrieves time-bucketed response time data for a specific time range. Used for lazy-loading chart
    data on zoom/pan (Grafana-style).

    Args:
        check_id (int):
        start_time (datetime.datetime):
        end_time (datetime.datetime):
        max_points (int | Unset):  Default: 200.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | HTTPValidationError
    """

    return (
        await asyncio_detailed(
            check_id=check_id,
            client=client,
            start_time=start_time,
            end_time=end_time,
            max_points=max_points,
        )
    ).parsed
