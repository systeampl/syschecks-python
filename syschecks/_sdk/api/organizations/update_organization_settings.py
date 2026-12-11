from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.organization_settings_response import OrganizationSettingsResponse
from ...models.organization_settings_update import OrganizationSettingsUpdate
from ...types import Response


def _get_kwargs(
    org_id: int,
    *,
    body: OrganizationSettingsUpdate,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/organizations/{org_id}/settings".format(
            org_id=quote(str(org_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> HTTPValidationError | OrganizationSettingsResponse | None:
    if response.status_code == 200:
        response_200 = OrganizationSettingsResponse.from_dict(response.json())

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
) -> Response[HTTPValidationError | OrganizationSettingsResponse]:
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
    body: OrganizationSettingsUpdate,
) -> Response[HTTPValidationError | OrganizationSettingsResponse]:
    """Update Organization Settings

     Update organization settings. Requires ADMIN access (OWNER to change SSO policies).

    Args:
        org_id (int):
        body (OrganizationSettingsUpdate): Schema for updating organization settings (all fields
            optional).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | OrganizationSettingsResponse]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: int,
    *,
    client: AuthenticatedClient,
    body: OrganizationSettingsUpdate,
) -> HTTPValidationError | OrganizationSettingsResponse | None:
    """Update Organization Settings

     Update organization settings. Requires ADMIN access (OWNER to change SSO policies).

    Args:
        org_id (int):
        body (OrganizationSettingsUpdate): Schema for updating organization settings (all fields
            optional).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | OrganizationSettingsResponse
    """

    return sync_detailed(
        org_id=org_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    org_id: int,
    *,
    client: AuthenticatedClient,
    body: OrganizationSettingsUpdate,
) -> Response[HTTPValidationError | OrganizationSettingsResponse]:
    """Update Organization Settings

     Update organization settings. Requires ADMIN access (OWNER to change SSO policies).

    Args:
        org_id (int):
        body (OrganizationSettingsUpdate): Schema for updating organization settings (all fields
            optional).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | OrganizationSettingsResponse]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: int,
    *,
    client: AuthenticatedClient,
    body: OrganizationSettingsUpdate,
) -> HTTPValidationError | OrganizationSettingsResponse | None:
    """Update Organization Settings

     Update organization settings. Requires ADMIN access (OWNER to change SSO policies).

    Args:
        org_id (int):
        body (OrganizationSettingsUpdate): Schema for updating organization settings (all fields
            optional).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | OrganizationSettingsResponse
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            client=client,
            body=body,
        )
    ).parsed
