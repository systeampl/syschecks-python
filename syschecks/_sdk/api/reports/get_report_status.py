from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.report_status_response import ReportStatusResponse
from ...types import Response


def _get_kwargs(
    report_uuid: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/reports/{report_uuid}/status".format(
            report_uuid=quote(str(report_uuid), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> HTTPValidationError | ReportStatusResponse | None:
    if response.status_code == 200:
        response_200 = ReportStatusResponse.from_dict(response.json())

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
) -> Response[HTTPValidationError | ReportStatusResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    report_uuid: str,
    *,
    client: AuthenticatedClient,
) -> Response[HTTPValidationError | ReportStatusResponse]:
    """Get Report Status

     Check the generation status of a report.

    Args:
        report_uuid (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | ReportStatusResponse]
    """

    kwargs = _get_kwargs(
        report_uuid=report_uuid,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    report_uuid: str,
    *,
    client: AuthenticatedClient,
) -> HTTPValidationError | ReportStatusResponse | None:
    """Get Report Status

     Check the generation status of a report.

    Args:
        report_uuid (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | ReportStatusResponse
    """

    return sync_detailed(
        report_uuid=report_uuid,
        client=client,
    ).parsed


async def asyncio_detailed(
    report_uuid: str,
    *,
    client: AuthenticatedClient,
) -> Response[HTTPValidationError | ReportStatusResponse]:
    """Get Report Status

     Check the generation status of a report.

    Args:
        report_uuid (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | ReportStatusResponse]
    """

    kwargs = _get_kwargs(
        report_uuid=report_uuid,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    report_uuid: str,
    *,
    client: AuthenticatedClient,
) -> HTTPValidationError | ReportStatusResponse | None:
    """Get Report Status

     Check the generation status of a report.

    Args:
        report_uuid (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | ReportStatusResponse
    """

    return (
        await asyncio_detailed(
            report_uuid=report_uuid,
            client=client,
        )
    ).parsed
