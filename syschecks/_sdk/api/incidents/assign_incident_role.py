from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...._files import json_or_bytes

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.role_assign_request import RoleAssignRequest
from ...types import Response


def _get_kwargs(
    org_id: int,
    incident_type: str,
    ref_id: int,
    *,
    body: RoleAssignRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/organizations/{org_id}/incidents/{incident_type}/{ref_id}/roles".format(
            org_id=quote(str(org_id), safe=""),
            incident_type=quote(str(incident_type), safe=""),
            ref_id=quote(str(ref_id), safe=""),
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
    org_id: int,
    incident_type: str,
    ref_id: int,
    *,
    client: AuthenticatedClient,
    body: RoleAssignRequest,
) -> Response[Any | HTTPValidationError]:
    """Assign Incident Role

     Assign a responder role to an org member for this incident (idempotent per role+user).

    Args:
        org_id (int):
        incident_type (str):
        ref_id (int):
        body (RoleAssignRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        incident_type=incident_type,
        ref_id=ref_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: int,
    incident_type: str,
    ref_id: int,
    *,
    client: AuthenticatedClient,
    body: RoleAssignRequest,
) -> Any | HTTPValidationError | None:
    """Assign Incident Role

     Assign a responder role to an org member for this incident (idempotent per role+user).

    Args:
        org_id (int):
        incident_type (str):
        ref_id (int):
        body (RoleAssignRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | HTTPValidationError
    """

    return sync_detailed(
        org_id=org_id,
        incident_type=incident_type,
        ref_id=ref_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    org_id: int,
    incident_type: str,
    ref_id: int,
    *,
    client: AuthenticatedClient,
    body: RoleAssignRequest,
) -> Response[Any | HTTPValidationError]:
    """Assign Incident Role

     Assign a responder role to an org member for this incident (idempotent per role+user).

    Args:
        org_id (int):
        incident_type (str):
        ref_id (int):
        body (RoleAssignRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        incident_type=incident_type,
        ref_id=ref_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: int,
    incident_type: str,
    ref_id: int,
    *,
    client: AuthenticatedClient,
    body: RoleAssignRequest,
) -> Any | HTTPValidationError | None:
    """Assign Incident Role

     Assign a responder role to an org member for this incident (idempotent per role+user).

    Args:
        org_id (int):
        incident_type (str):
        ref_id (int):
        body (RoleAssignRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | HTTPValidationError
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            incident_type=incident_type,
            ref_id=ref_id,
            client=client,
            body=body,
        )
    ).parsed
