from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...._files import json_or_bytes

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    check_id: int,
    *,
    domain_alert_enabled: bool,
    domain_alert_days: str | Unset = "30,14,7",
    domain_alert_channel_ids: None | str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["domain_alert_enabled"] = domain_alert_enabled

    params["domain_alert_days"] = domain_alert_days

    json_domain_alert_channel_ids: None | str | Unset
    if isinstance(domain_alert_channel_ids, Unset):
        json_domain_alert_channel_ids = UNSET
    else:
        json_domain_alert_channel_ids = domain_alert_channel_ids
    params["domain_alert_channel_ids"] = json_domain_alert_channel_ids

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/checks/{check_id}/domain-alerts".format(
            check_id=quote(str(check_id), safe=""),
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
    check_id: int,
    *,
    client: AuthenticatedClient,
    domain_alert_enabled: bool,
    domain_alert_days: str | Unset = "30,14,7",
    domain_alert_channel_ids: None | str | Unset = UNSET,
) -> Response[Any | HTTPValidationError]:
    """Configure domain expiry alerts

     Enable/disable domain WHOIS expiry alerts and set alert thresholds (for DNS checks).

    Args:
        check_id (int):
        domain_alert_enabled (bool):
        domain_alert_days (str | Unset):  Default: '30,14,7'.
        domain_alert_channel_ids (None | str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        check_id=check_id,
        domain_alert_enabled=domain_alert_enabled,
        domain_alert_days=domain_alert_days,
        domain_alert_channel_ids=domain_alert_channel_ids,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    check_id: int,
    *,
    client: AuthenticatedClient,
    domain_alert_enabled: bool,
    domain_alert_days: str | Unset = "30,14,7",
    domain_alert_channel_ids: None | str | Unset = UNSET,
) -> Any | HTTPValidationError | None:
    """Configure domain expiry alerts

     Enable/disable domain WHOIS expiry alerts and set alert thresholds (for DNS checks).

    Args:
        check_id (int):
        domain_alert_enabled (bool):
        domain_alert_days (str | Unset):  Default: '30,14,7'.
        domain_alert_channel_ids (None | str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | HTTPValidationError
    """

    return sync_detailed(
        check_id=check_id,
        client=client,
        domain_alert_enabled=domain_alert_enabled,
        domain_alert_days=domain_alert_days,
        domain_alert_channel_ids=domain_alert_channel_ids,
    ).parsed


async def asyncio_detailed(
    check_id: int,
    *,
    client: AuthenticatedClient,
    domain_alert_enabled: bool,
    domain_alert_days: str | Unset = "30,14,7",
    domain_alert_channel_ids: None | str | Unset = UNSET,
) -> Response[Any | HTTPValidationError]:
    """Configure domain expiry alerts

     Enable/disable domain WHOIS expiry alerts and set alert thresholds (for DNS checks).

    Args:
        check_id (int):
        domain_alert_enabled (bool):
        domain_alert_days (str | Unset):  Default: '30,14,7'.
        domain_alert_channel_ids (None | str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        check_id=check_id,
        domain_alert_enabled=domain_alert_enabled,
        domain_alert_days=domain_alert_days,
        domain_alert_channel_ids=domain_alert_channel_ids,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    check_id: int,
    *,
    client: AuthenticatedClient,
    domain_alert_enabled: bool,
    domain_alert_days: str | Unset = "30,14,7",
    domain_alert_channel_ids: None | str | Unset = UNSET,
) -> Any | HTTPValidationError | None:
    """Configure domain expiry alerts

     Enable/disable domain WHOIS expiry alerts and set alert thresholds (for DNS checks).

    Args:
        check_id (int):
        domain_alert_enabled (bool):
        domain_alert_days (str | Unset):  Default: '30,14,7'.
        domain_alert_channel_ids (None | str | Unset):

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
            domain_alert_enabled=domain_alert_enabled,
            domain_alert_days=domain_alert_days,
            domain_alert_channel_ids=domain_alert_channel_ids,
        )
    ).parsed
