from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.check_run_now_response import CheckRunNowResponse
from ...models.http_validation_error import HTTPValidationError
from ...types import Response


def _get_kwargs(
    check_id: int,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/checks/{check_id}/run-now".format(
            check_id=quote(str(check_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | CheckRunNowResponse | HTTPValidationError | None:
    if response.status_code == 200:
        response_200 = CheckRunNowResponse.from_dict(response.json())

        return response_200

    if response.status_code == 422:
        response_422 = HTTPValidationError.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = cast(Any, None)
        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | CheckRunNowResponse | HTTPValidationError]:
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
) -> Response[Any | CheckRunNowResponse | HTTPValidationError]:
    """Run a check immediately

     Queue an immediate execution of a check. Rate limited to 5/minute. Returns a run_id: poll GET
    /api/checks/{check_id}/runs/{run_id} until its status is succeeded, failed or timeout. While plan
    interval limits are enforced, a run is refused with 429 and Retry-After until the plan's minimum
    interval has passed since the check last ran. Checks run by geo locations or private agents run once
    on every location that runs them, within about a minute; a new request for such a check is refused
    with 429 and Retry-After while one is pending and until max(60 s, the plan's minimum interval) has
    passed since the last request. An organization can make at most 30 run-now requests a minute.

    Args:
        check_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | CheckRunNowResponse | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        check_id=check_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    check_id: int,
    *,
    client: AuthenticatedClient,
) -> Any | CheckRunNowResponse | HTTPValidationError | None:
    """Run a check immediately

     Queue an immediate execution of a check. Rate limited to 5/minute. Returns a run_id: poll GET
    /api/checks/{check_id}/runs/{run_id} until its status is succeeded, failed or timeout. While plan
    interval limits are enforced, a run is refused with 429 and Retry-After until the plan's minimum
    interval has passed since the check last ran. Checks run by geo locations or private agents run once
    on every location that runs them, within about a minute; a new request for such a check is refused
    with 429 and Retry-After while one is pending and until max(60 s, the plan's minimum interval) has
    passed since the last request. An organization can make at most 30 run-now requests a minute.

    Args:
        check_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | CheckRunNowResponse | HTTPValidationError
    """

    return sync_detailed(
        check_id=check_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    check_id: int,
    *,
    client: AuthenticatedClient,
) -> Response[Any | CheckRunNowResponse | HTTPValidationError]:
    """Run a check immediately

     Queue an immediate execution of a check. Rate limited to 5/minute. Returns a run_id: poll GET
    /api/checks/{check_id}/runs/{run_id} until its status is succeeded, failed or timeout. While plan
    interval limits are enforced, a run is refused with 429 and Retry-After until the plan's minimum
    interval has passed since the check last ran. Checks run by geo locations or private agents run once
    on every location that runs them, within about a minute; a new request for such a check is refused
    with 429 and Retry-After while one is pending and until max(60 s, the plan's minimum interval) has
    passed since the last request. An organization can make at most 30 run-now requests a minute.

    Args:
        check_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | CheckRunNowResponse | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        check_id=check_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    check_id: int,
    *,
    client: AuthenticatedClient,
) -> Any | CheckRunNowResponse | HTTPValidationError | None:
    """Run a check immediately

     Queue an immediate execution of a check. Rate limited to 5/minute. Returns a run_id: poll GET
    /api/checks/{check_id}/runs/{run_id} until its status is succeeded, failed or timeout. While plan
    interval limits are enforced, a run is refused with 429 and Retry-After until the plan's minimum
    interval has passed since the check last ran. Checks run by geo locations or private agents run once
    on every location that runs them, within about a minute; a new request for such a check is refused
    with 429 and Retry-After while one is pending and until max(60 s, the plan's minimum interval) has
    passed since the last request. An organization can make at most 30 run-now requests a minute.

    Args:
        check_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | CheckRunNowResponse | HTTPValidationError
    """

    return (
        await asyncio_detailed(
            check_id=check_id,
            client=client,
        )
    ).parsed
