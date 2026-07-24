from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    slug: str,
    *,
    days: int | Unset = 30,
    day: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["days"] = days

    params["day"] = day

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/status-pages/public/{slug}/incidents".format(
            slug=quote(str(slug), safe=""),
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
    slug: str,
    *,
    client: AuthenticatedClient | Client,
    days: int | Unset = 30,
    day: str | Unset = UNSET,
) -> Response[Any | HTTPValidationError]:
    """Get Public Incidents

     Recent incidents for a public status page (no auth).

    With `?day=YYYY-MM-DD`, returns that one day instead of the rolling window. The 90-day bars are
    clickable for all 90 days, but the rolling feed's transition cap only reaches back ~17 days on a
    busy page, so the older bars had no card to scroll to and the click died silently. A day is
    bounded by nature, so it can be answered in full.

    Args:
        slug (str):
        days (int | Unset):  Default: 30.
        day (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        slug=slug,
        days=days,
        day=day,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    slug: str,
    *,
    client: AuthenticatedClient | Client,
    days: int | Unset = 30,
    day: str | Unset = UNSET,
) -> Any | HTTPValidationError | None:
    """Get Public Incidents

     Recent incidents for a public status page (no auth).

    With `?day=YYYY-MM-DD`, returns that one day instead of the rolling window. The 90-day bars are
    clickable for all 90 days, but the rolling feed's transition cap only reaches back ~17 days on a
    busy page, so the older bars had no card to scroll to and the click died silently. A day is
    bounded by nature, so it can be answered in full.

    Args:
        slug (str):
        days (int | Unset):  Default: 30.
        day (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | HTTPValidationError
    """

    return sync_detailed(
        slug=slug,
        client=client,
        days=days,
        day=day,
    ).parsed


async def asyncio_detailed(
    slug: str,
    *,
    client: AuthenticatedClient | Client,
    days: int | Unset = 30,
    day: str | Unset = UNSET,
) -> Response[Any | HTTPValidationError]:
    """Get Public Incidents

     Recent incidents for a public status page (no auth).

    With `?day=YYYY-MM-DD`, returns that one day instead of the rolling window. The 90-day bars are
    clickable for all 90 days, but the rolling feed's transition cap only reaches back ~17 days on a
    busy page, so the older bars had no card to scroll to and the click died silently. A day is
    bounded by nature, so it can be answered in full.

    Args:
        slug (str):
        days (int | Unset):  Default: 30.
        day (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        slug=slug,
        days=days,
        day=day,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    slug: str,
    *,
    client: AuthenticatedClient | Client,
    days: int | Unset = 30,
    day: str | Unset = UNSET,
) -> Any | HTTPValidationError | None:
    """Get Public Incidents

     Recent incidents for a public status page (no auth).

    With `?day=YYYY-MM-DD`, returns that one day instead of the rolling window. The 90-day bars are
    clickable for all 90 days, but the rolling feed's transition cap only reaches back ~17 days on a
    busy page, so the older bars had no card to scroll to and the click died silently. A day is
    bounded by nature, so it can be answered in full.

    Args:
        slug (str):
        days (int | Unset):  Default: 30.
        day (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | HTTPValidationError
    """

    return (
        await asyncio_detailed(
            slug=slug,
            client=client,
            days=days,
            day=day,
        )
    ).parsed
