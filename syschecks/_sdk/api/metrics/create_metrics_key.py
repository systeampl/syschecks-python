from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.metrics_key_create import MetricsKeyCreate
from ...models.metrics_key_created_response import MetricsKeyCreatedResponse
from ...types import Response


def _get_kwargs(
    project_id: int,
    *,
    body: MetricsKeyCreate,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/projects/{project_id}/metrics-keys".format(
            project_id=quote(str(project_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> HTTPValidationError | MetricsKeyCreatedResponse | None:
    if response.status_code == 201:
        response_201 = MetricsKeyCreatedResponse.from_dict(response.json())

        return response_201

    if response.status_code == 422:
        response_422 = HTTPValidationError.from_dict(response.json())

        return response_422

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[HTTPValidationError | MetricsKeyCreatedResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    project_id: int,
    *,
    client: AuthenticatedClient,
    body: MetricsKeyCreate,
) -> Response[HTTPValidationError | MetricsKeyCreatedResponse]:
    """Create metrics key

     Create a new metrics key for Prometheus scraping. Requires ADMIN access to the project's
    organization.

    Args:
        project_id (int):
        body (MetricsKeyCreate): Create a new Metrics Key for Prometheus scraping.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | MetricsKeyCreatedResponse]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    project_id: int,
    *,
    client: AuthenticatedClient,
    body: MetricsKeyCreate,
) -> HTTPValidationError | MetricsKeyCreatedResponse | None:
    """Create metrics key

     Create a new metrics key for Prometheus scraping. Requires ADMIN access to the project's
    organization.

    Args:
        project_id (int):
        body (MetricsKeyCreate): Create a new Metrics Key for Prometheus scraping.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | MetricsKeyCreatedResponse
    """

    return sync_detailed(
        project_id=project_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    project_id: int,
    *,
    client: AuthenticatedClient,
    body: MetricsKeyCreate,
) -> Response[HTTPValidationError | MetricsKeyCreatedResponse]:
    """Create metrics key

     Create a new metrics key for Prometheus scraping. Requires ADMIN access to the project's
    organization.

    Args:
        project_id (int):
        body (MetricsKeyCreate): Create a new Metrics Key for Prometheus scraping.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | MetricsKeyCreatedResponse]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    project_id: int,
    *,
    client: AuthenticatedClient,
    body: MetricsKeyCreate,
) -> HTTPValidationError | MetricsKeyCreatedResponse | None:
    """Create metrics key

     Create a new metrics key for Prometheus scraping. Requires ADMIN access to the project's
    organization.

    Args:
        project_id (int):
        body (MetricsKeyCreate): Create a new Metrics Key for Prometheus scraping.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | MetricsKeyCreatedResponse
    """

    return (
        await asyncio_detailed(
            project_id=project_id,
            client=client,
            body=body,
        )
    ).parsed
