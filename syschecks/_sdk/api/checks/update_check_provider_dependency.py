from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...._files import json_or_bytes

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.body_update_check_provider_dependency_api_checks_check_id_provider_dependencies_link_id_put import (
    BodyUpdateCheckProviderDependencyApiChecksCheckIdProviderDependenciesLinkIdPut,
)
from ...models.http_validation_error import HTTPValidationError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    check_id: int,
    link_id: int,
    *,
    body: BodyUpdateCheckProviderDependencyApiChecksCheckIdProviderDependenciesLinkIdPut
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/checks/{check_id}/provider-dependencies/{link_id}".format(
            check_id=quote(str(check_id), safe=""),
            link_id=quote(str(link_id), safe=""),
        ),
    }

    if not isinstance(body, Unset):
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
    link_id: int,
    *,
    client: AuthenticatedClient,
    body: BodyUpdateCheckProviderDependencyApiChecksCheckIdProviderDependenciesLinkIdPut
    | Unset = UNSET,
) -> Response[Any | HTTPValidationError]:
    """Update Check Provider Dependency

     Confirm or update an external provider link.

    Args:
        check_id (int):
        link_id (int):
        body (BodyUpdateCheckProviderDependencyApiChecksCheckIdProviderDependenciesLinkIdPut |
            Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        check_id=check_id,
        link_id=link_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    check_id: int,
    link_id: int,
    *,
    client: AuthenticatedClient,
    body: BodyUpdateCheckProviderDependencyApiChecksCheckIdProviderDependenciesLinkIdPut
    | Unset = UNSET,
) -> Any | HTTPValidationError | None:
    """Update Check Provider Dependency

     Confirm or update an external provider link.

    Args:
        check_id (int):
        link_id (int):
        body (BodyUpdateCheckProviderDependencyApiChecksCheckIdProviderDependenciesLinkIdPut |
            Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | HTTPValidationError
    """

    return sync_detailed(
        check_id=check_id,
        link_id=link_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    check_id: int,
    link_id: int,
    *,
    client: AuthenticatedClient,
    body: BodyUpdateCheckProviderDependencyApiChecksCheckIdProviderDependenciesLinkIdPut
    | Unset = UNSET,
) -> Response[Any | HTTPValidationError]:
    """Update Check Provider Dependency

     Confirm or update an external provider link.

    Args:
        check_id (int):
        link_id (int):
        body (BodyUpdateCheckProviderDependencyApiChecksCheckIdProviderDependenciesLinkIdPut |
            Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        check_id=check_id,
        link_id=link_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    check_id: int,
    link_id: int,
    *,
    client: AuthenticatedClient,
    body: BodyUpdateCheckProviderDependencyApiChecksCheckIdProviderDependenciesLinkIdPut
    | Unset = UNSET,
) -> Any | HTTPValidationError | None:
    """Update Check Provider Dependency

     Confirm or update an external provider link.

    Args:
        check_id (int):
        link_id (int):
        body (BodyUpdateCheckProviderDependencyApiChecksCheckIdProviderDependenciesLinkIdPut |
            Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | HTTPValidationError
    """

    return (
        await asyncio_detailed(
            check_id=check_id,
            link_id=link_id,
            client=client,
            body=body,
        )
    ).parsed
