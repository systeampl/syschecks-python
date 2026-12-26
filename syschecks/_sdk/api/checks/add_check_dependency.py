from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...._files import json_or_bytes

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.add_check_dependency_body import AddCheckDependencyBody
from ...models.http_validation_error import HTTPValidationError
from ...types import Response


def _get_kwargs(
    check_id: int,
    *,
    body: AddCheckDependencyBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/checks/{check_id}/dependencies".format(
            check_id=quote(str(check_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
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
    check_id: int,
    *,
    client: AuthenticatedClient,
    body: AddCheckDependencyBody,
) -> Response[Any | HTTPValidationError]:
    """Add a check dependency

     Create a parent-child dependency between two checks. One of parent_check_id or child_check_id must
    match check_id.

    Args:
        check_id (int):
        body (AddCheckDependencyBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | HTTPValidationError]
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
    body: AddCheckDependencyBody,
) -> Any | HTTPValidationError | None:
    """Add a check dependency

     Create a parent-child dependency between two checks. One of parent_check_id or child_check_id must
    match check_id.

    Args:
        check_id (int):
        body (AddCheckDependencyBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | HTTPValidationError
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
    body: AddCheckDependencyBody,
) -> Response[Any | HTTPValidationError]:
    """Add a check dependency

     Create a parent-child dependency between two checks. One of parent_check_id or child_check_id must
    match check_id.

    Args:
        check_id (int):
        body (AddCheckDependencyBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | HTTPValidationError]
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
    body: AddCheckDependencyBody,
) -> Any | HTTPValidationError | None:
    """Add a check dependency

     Create a parent-child dependency between two checks. One of parent_check_id or child_check_id must
    match check_id.

    Args:
        check_id (int):
        body (AddCheckDependencyBody):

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
            body=body,
        )
    ).parsed
