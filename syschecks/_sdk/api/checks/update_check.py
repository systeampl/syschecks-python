from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.check_response import CheckResponse
from ...models.check_update import CheckUpdate
from ...models.http_validation_error import HTTPValidationError
from ...types import Response


def _get_kwargs(
    check_id: int,
    *,
    body: CheckUpdate,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/checks/{check_id}".format(
            check_id=quote(str(check_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> CheckResponse | HTTPValidationError | None:
    if response.status_code == 200:
        response_200 = CheckResponse.from_dict(response.json())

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
) -> Response[CheckResponse | HTTPValidationError]:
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
    body: CheckUpdate,
) -> Response[CheckResponse | HTTPValidationError]:
    """Update a check

     Updates an existing health check. Users can only modify their own checks, while Admins and
    Superadmins can modify any check.

    Args:
        check_id (int):
        body (CheckUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CheckResponse | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        check_id=check_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    check_id: int,
    *,
    client: AuthenticatedClient,
    body: CheckUpdate,
) -> CheckResponse | HTTPValidationError | None:
    """Update a check

     Updates an existing health check. Users can only modify their own checks, while Admins and
    Superadmins can modify any check.

    Args:
        check_id (int):
        body (CheckUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CheckResponse | HTTPValidationError
    """

    return sync_detailed(
        check_id=check_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    check_id: int,
    *,
    client: AuthenticatedClient,
    body: CheckUpdate,
) -> Response[CheckResponse | HTTPValidationError]:
    """Update a check

     Updates an existing health check. Users can only modify their own checks, while Admins and
    Superadmins can modify any check.

    Args:
        check_id (int):
        body (CheckUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CheckResponse | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        check_id=check_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    check_id: int,
    *,
    client: AuthenticatedClient,
    body: CheckUpdate,
) -> CheckResponse | HTTPValidationError | None:
    """Update a check

     Updates an existing health check. Users can only modify their own checks, while Admins and
    Superadmins can modify any check.

    Args:
        check_id (int):
        body (CheckUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CheckResponse | HTTPValidationError
    """

    return (
        await asyncio_detailed(
            check_id=check_id,
            client=client,
            body=body,
        )
    ).parsed
