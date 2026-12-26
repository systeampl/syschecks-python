from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...._files import json_or_bytes

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.export_postmortem_audience import ExportPostmortemAudience
from ...models.http_validation_error import HTTPValidationError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    org_id: int,
    pm_id: int,
    *,
    format_: str,
    audience: ExportPostmortemAudience | Unset = ExportPostmortemAudience.INTERNAL,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["format"] = format_

    json_audience: str | Unset = UNSET
    if not isinstance(audience, Unset):
        json_audience = audience.value

    params["audience"] = json_audience

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/organizations/{org_id}/postmortems/{pm_id}/export".format(
            org_id=quote(str(org_id), safe=""),
            pm_id=quote(str(pm_id), safe=""),
        ),
        "params": params,
    }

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
    pm_id: int,
    *,
    client: AuthenticatedClient,
    format_: str,
    audience: ExportPostmortemAudience | Unset = ExportPostmortemAudience.INTERNAL,
) -> Response[Any | HTTPValidationError]:
    """Export Postmortem

     Export postmortem as PDF or Markdown; for customers without anything internal.

    Args:
        org_id (int):
        pm_id (int):
        format_ (str):
        audience (ExportPostmortemAudience | Unset):  Default: ExportPostmortemAudience.INTERNAL.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        pm_id=pm_id,
        format_=format_,
        audience=audience,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: int,
    pm_id: int,
    *,
    client: AuthenticatedClient,
    format_: str,
    audience: ExportPostmortemAudience | Unset = ExportPostmortemAudience.INTERNAL,
) -> Any | HTTPValidationError | None:
    """Export Postmortem

     Export postmortem as PDF or Markdown; for customers without anything internal.

    Args:
        org_id (int):
        pm_id (int):
        format_ (str):
        audience (ExportPostmortemAudience | Unset):  Default: ExportPostmortemAudience.INTERNAL.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | HTTPValidationError
    """

    return sync_detailed(
        org_id=org_id,
        pm_id=pm_id,
        client=client,
        format_=format_,
        audience=audience,
    ).parsed


async def asyncio_detailed(
    org_id: int,
    pm_id: int,
    *,
    client: AuthenticatedClient,
    format_: str,
    audience: ExportPostmortemAudience | Unset = ExportPostmortemAudience.INTERNAL,
) -> Response[Any | HTTPValidationError]:
    """Export Postmortem

     Export postmortem as PDF or Markdown; for customers without anything internal.

    Args:
        org_id (int):
        pm_id (int):
        format_ (str):
        audience (ExportPostmortemAudience | Unset):  Default: ExportPostmortemAudience.INTERNAL.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        pm_id=pm_id,
        format_=format_,
        audience=audience,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: int,
    pm_id: int,
    *,
    client: AuthenticatedClient,
    format_: str,
    audience: ExportPostmortemAudience | Unset = ExportPostmortemAudience.INTERNAL,
) -> Any | HTTPValidationError | None:
    """Export Postmortem

     Export postmortem as PDF or Markdown; for customers without anything internal.

    Args:
        org_id (int):
        pm_id (int):
        format_ (str):
        audience (ExportPostmortemAudience | Unset):  Default: ExportPostmortemAudience.INTERNAL.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | HTTPValidationError
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            pm_id=pm_id,
            client=client,
            format_=format_,
            audience=audience,
        )
    ).parsed
