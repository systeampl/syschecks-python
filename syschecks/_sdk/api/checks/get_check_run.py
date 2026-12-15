from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.check_run_response import CheckRunResponse
from ...models.http_validation_error import HTTPValidationError
from ...types import Response


def _get_kwargs(
    check_id: int,
    run_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/checks/{check_id}/runs/{run_id}".format(
            check_id=quote(str(check_id), safe=""),
            run_id=quote(str(run_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> CheckRunResponse | HTTPValidationError | None:
    if response.status_code == 200:
        response_200 = CheckRunResponse.from_dict(response.json())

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
) -> Response[CheckRunResponse | HTTPValidationError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    check_id: int,
    run_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[CheckRunResponse | HTTPValidationError]:
    """Get a run-now result

     Status of a run started with POST /api/checks/{check_id}/run-now: queued, running, or the terminal
    succeeded (result set), failed or timeout (error set). Rate limited to 30/minute.

    Args:
        check_id (int):
        run_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CheckRunResponse | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        check_id=check_id,
        run_id=run_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    check_id: int,
    run_id: str,
    *,
    client: AuthenticatedClient,
) -> CheckRunResponse | HTTPValidationError | None:
    """Get a run-now result

     Status of a run started with POST /api/checks/{check_id}/run-now: queued, running, or the terminal
    succeeded (result set), failed or timeout (error set). Rate limited to 30/minute.

    Args:
        check_id (int):
        run_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CheckRunResponse | HTTPValidationError
    """

    return sync_detailed(
        check_id=check_id,
        run_id=run_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    check_id: int,
    run_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[CheckRunResponse | HTTPValidationError]:
    """Get a run-now result

     Status of a run started with POST /api/checks/{check_id}/run-now: queued, running, or the terminal
    succeeded (result set), failed or timeout (error set). Rate limited to 30/minute.

    Args:
        check_id (int):
        run_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CheckRunResponse | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        check_id=check_id,
        run_id=run_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    check_id: int,
    run_id: str,
    *,
    client: AuthenticatedClient,
) -> CheckRunResponse | HTTPValidationError | None:
    """Get a run-now result

     Status of a run started with POST /api/checks/{check_id}/run-now: queued, running, or the terminal
    succeeded (result set), failed or timeout (error set). Rate limited to 30/minute.

    Args:
        check_id (int):
        run_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CheckRunResponse | HTTPValidationError
    """

    return (
        await asyncio_detailed(
            check_id=check_id,
            run_id=run_id,
            client=client,
        )
    ).parsed
