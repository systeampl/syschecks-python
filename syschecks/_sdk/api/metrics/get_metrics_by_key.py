from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    metrics_key: str,
    *,
    format_: str | Unset = "prometheus",
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["format"] = format_

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/metrics/{metrics_key}".format(
            metrics_key=quote(str(metrics_key), safe=""),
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
    metrics_key: str,
    *,
    client: AuthenticatedClient | Client,
    format_: str | Unset = "prometheus",
) -> Response[Any | HTTPValidationError]:
    """Metrics scrape endpoint (key-in-URL auth)

     Returns metrics for all active checks in the project. Authenticated via metrics key in URL. Supports
    Prometheus text (?format=prometheus, default) and OTLP JSON (?format=otlp).

    Args:
        metrics_key (str):
        format_ (str | Unset):  Default: 'prometheus'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        metrics_key=metrics_key,
        format_=format_,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    metrics_key: str,
    *,
    client: AuthenticatedClient | Client,
    format_: str | Unset = "prometheus",
) -> Any | HTTPValidationError | None:
    """Metrics scrape endpoint (key-in-URL auth)

     Returns metrics for all active checks in the project. Authenticated via metrics key in URL. Supports
    Prometheus text (?format=prometheus, default) and OTLP JSON (?format=otlp).

    Args:
        metrics_key (str):
        format_ (str | Unset):  Default: 'prometheus'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | HTTPValidationError
    """

    return sync_detailed(
        metrics_key=metrics_key,
        client=client,
        format_=format_,
    ).parsed


async def asyncio_detailed(
    metrics_key: str,
    *,
    client: AuthenticatedClient | Client,
    format_: str | Unset = "prometheus",
) -> Response[Any | HTTPValidationError]:
    """Metrics scrape endpoint (key-in-URL auth)

     Returns metrics for all active checks in the project. Authenticated via metrics key in URL. Supports
    Prometheus text (?format=prometheus, default) and OTLP JSON (?format=otlp).

    Args:
        metrics_key (str):
        format_ (str | Unset):  Default: 'prometheus'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        metrics_key=metrics_key,
        format_=format_,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    metrics_key: str,
    *,
    client: AuthenticatedClient | Client,
    format_: str | Unset = "prometheus",
) -> Any | HTTPValidationError | None:
    """Metrics scrape endpoint (key-in-URL auth)

     Returns metrics for all active checks in the project. Authenticated via metrics key in URL. Supports
    Prometheus text (?format=prometheus, default) and OTLP JSON (?format=otlp).

    Args:
        metrics_key (str):
        format_ (str | Unset):  Default: 'prometheus'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | HTTPValidationError
    """

    return (
        await asyncio_detailed(
            metrics_key=metrics_key,
            client=client,
            format_=format_,
        )
    ).parsed
