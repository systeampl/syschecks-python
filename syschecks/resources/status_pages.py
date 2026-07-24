"""Auto-generated resource facade. Do not edit by hand."""
from __future__ import annotations

from syschecks._sdk.models.http_validation_error import HTTPValidationError
from syschecks._sdk.models.status_page_create import StatusPageCreate
from syschecks._sdk.models.status_page_response import StatusPageResponse
from syschecks._sdk.models.status_page_update import StatusPageUpdate
from syschecks._sdk.models.subscribe_request import SubscribeRequest
from syschecks._sdk.types import UNSET
from syschecks._sdk.types import Unset
from typing import Any
from .._sdk.api.status_pages import confirm_subscription as _confirm_subscription
from .._sdk.api.status_pages import create_status_page as _create_status_page
from .._sdk.api.status_pages import delete_status_page as _delete_status_page
from .._sdk.api.status_pages import domain_check as _domain_check
from .._sdk.api.status_pages import download_public_report as _download_public_report
from .._sdk.api.status_pages import get_domain_status as _get_domain_status
from .._sdk.api.status_pages import get_private_status_page as _get_private_status_page
from .._sdk.api.status_pages import get_public_daily_status as _get_public_daily_status
from .._sdk.api.status_pages import get_public_incidents as _get_public_incidents
from .._sdk.api.status_pages import get_public_status_page as _get_public_status_page
from .._sdk.api.status_pages import get_public_uptime as _get_public_uptime
from .._sdk.api.status_pages import get_status_page as _get_status_page
from .._sdk.api.status_pages import get_status_page_atom_feed as _get_status_page_atom_feed
from .._sdk.api.status_pages import get_status_page_by_domain as _get_status_page_by_domain
from .._sdk.api.status_pages import list_status_pages as _list_status_pages
from .._sdk.api.status_pages import list_verified_domains as _list_verified_domains
from .._sdk.api.status_pages import subscribe_to_status_page as _subscribe_to_status_page
from .._sdk.api.status_pages import unsubscribe as _unsubscribe
from .._sdk.api.status_pages import update_status_page as _update_status_page
from .._sdk.api.status_pages import verify_custom_domain as _verify_custom_domain


class StatusPages:
    def __init__(self, client) -> None:
        self._client = client

    def confirm_subscription(self, slug: str, token: str) -> Any | HTTPValidationError | None:
        return _confirm_subscription.sync(client=self._client, slug=slug, token=token)

    def create_status_page(self, *, body: StatusPageCreate) -> HTTPValidationError | StatusPageResponse | None:
        return _create_status_page.sync(client=self._client, body=body)

    def delete_status_page(self, page_id: int) -> Any | HTTPValidationError | None:
        return _delete_status_page.sync(client=self._client, page_id=page_id)

    def domain_check(self) -> syschecks._sdk.types.Response[typing.Any]:
        return _domain_check.sync_detailed(client=self._client)

    def download_public_report(self, slug: str, *, format_: str | Unset = 'csv', period: str | Unset = '30d') -> Any | HTTPValidationError | None:
        return _download_public_report.sync(client=self._client, slug=slug, format_=format_, period=period)

    def get_domain_status(self, page_id: int) -> Any | HTTPValidationError | None:
        return _get_domain_status.sync(client=self._client, page_id=page_id)

    def get_private_status_page(self, slug: str) -> Any | HTTPValidationError | None:
        return _get_private_status_page.sync(client=self._client, slug=slug)

    def get_public_daily_status(self, slug: str, *, days: int | Unset = 90) -> Any | HTTPValidationError | None:
        return _get_public_daily_status.sync(client=self._client, slug=slug, days=days)

    def get_public_incidents(self, slug: str, *, days: int | Unset = 30, day: str | Unset = UNSET) -> Any | HTTPValidationError | None:
        return _get_public_incidents.sync(client=self._client, slug=slug, days=days, day=day)

    def get_public_status_page(self, slug: str) -> Any | HTTPValidationError | None:
        return _get_public_status_page.sync(client=self._client, slug=slug)

    def get_public_uptime(self, slug: str) -> Any | HTTPValidationError | None:
        return _get_public_uptime.sync(client=self._client, slug=slug)

    def get_status_page(self, page_id: int) -> HTTPValidationError | StatusPageResponse | None:
        return _get_status_page.sync(client=self._client, page_id=page_id)

    def get_status_page_atom_feed(self, slug: str) -> Any | HTTPValidationError | None:
        return _get_status_page_atom_feed.sync(client=self._client, slug=slug)

    def get_status_page_by_domain(self, domain: str) -> Any | HTTPValidationError | None:
        return _get_status_page_by_domain.sync(client=self._client, domain=domain)

    def list_status_pages(self, *, organization_id: int | Unset | None = UNSET) -> HTTPValidationError | list[StatusPageResponse] | None:
        return _list_status_pages.sync(client=self._client, organization_id=organization_id)

    def list_verified_domains(self) -> syschecks._sdk.types.Response[typing.Any]:
        return _list_verified_domains.sync_detailed(client=self._client)

    def subscribe_to_status_page(self, slug: str, *, body: SubscribeRequest) -> Any | HTTPValidationError | None:
        return _subscribe_to_status_page.sync(client=self._client, slug=slug, body=body)

    def unsubscribe(self, slug: str, token: str) -> Any | HTTPValidationError | None:
        return _unsubscribe.sync(client=self._client, slug=slug, token=token)

    def update_status_page(self, page_id: int, *, body: StatusPageUpdate) -> HTTPValidationError | StatusPageResponse | None:
        return _update_status_page.sync(client=self._client, page_id=page_id, body=body)

    def verify_custom_domain(self, page_id: int) -> Any | HTTPValidationError | None:
        return _verify_custom_domain.sync(client=self._client, page_id=page_id)


class AsyncStatusPages:
    def __init__(self, client) -> None:
        self._client = client

    async def confirm_subscription(self, slug: str, token: str) -> Any | HTTPValidationError | None:
        return await _confirm_subscription.asyncio(client=self._client, slug=slug, token=token)

    async def create_status_page(self, *, body: StatusPageCreate) -> HTTPValidationError | StatusPageResponse | None:
        return await _create_status_page.asyncio(client=self._client, body=body)

    async def delete_status_page(self, page_id: int) -> Any | HTTPValidationError | None:
        return await _delete_status_page.asyncio(client=self._client, page_id=page_id)

    async def domain_check(self) -> syschecks._sdk.types.Response[typing.Any]:
        return await _domain_check.asyncio_detailed(client=self._client)

    async def download_public_report(self, slug: str, *, format_: str | Unset = 'csv', period: str | Unset = '30d') -> Any | HTTPValidationError | None:
        return await _download_public_report.asyncio(client=self._client, slug=slug, format_=format_, period=period)

    async def get_domain_status(self, page_id: int) -> Any | HTTPValidationError | None:
        return await _get_domain_status.asyncio(client=self._client, page_id=page_id)

    async def get_private_status_page(self, slug: str) -> Any | HTTPValidationError | None:
        return await _get_private_status_page.asyncio(client=self._client, slug=slug)

    async def get_public_daily_status(self, slug: str, *, days: int | Unset = 90) -> Any | HTTPValidationError | None:
        return await _get_public_daily_status.asyncio(client=self._client, slug=slug, days=days)

    async def get_public_incidents(self, slug: str, *, days: int | Unset = 30, day: str | Unset = UNSET) -> Any | HTTPValidationError | None:
        return await _get_public_incidents.asyncio(client=self._client, slug=slug, days=days, day=day)

    async def get_public_status_page(self, slug: str) -> Any | HTTPValidationError | None:
        return await _get_public_status_page.asyncio(client=self._client, slug=slug)

    async def get_public_uptime(self, slug: str) -> Any | HTTPValidationError | None:
        return await _get_public_uptime.asyncio(client=self._client, slug=slug)

    async def get_status_page(self, page_id: int) -> HTTPValidationError | StatusPageResponse | None:
        return await _get_status_page.asyncio(client=self._client, page_id=page_id)

    async def get_status_page_atom_feed(self, slug: str) -> Any | HTTPValidationError | None:
        return await _get_status_page_atom_feed.asyncio(client=self._client, slug=slug)

    async def get_status_page_by_domain(self, domain: str) -> Any | HTTPValidationError | None:
        return await _get_status_page_by_domain.asyncio(client=self._client, domain=domain)

    async def list_status_pages(self, *, organization_id: int | Unset | None = UNSET) -> HTTPValidationError | list[StatusPageResponse] | None:
        return await _list_status_pages.asyncio(client=self._client, organization_id=organization_id)

    async def list_verified_domains(self) -> syschecks._sdk.types.Response[typing.Any]:
        return await _list_verified_domains.asyncio_detailed(client=self._client)

    async def subscribe_to_status_page(self, slug: str, *, body: SubscribeRequest) -> Any | HTTPValidationError | None:
        return await _subscribe_to_status_page.asyncio(client=self._client, slug=slug, body=body)

    async def unsubscribe(self, slug: str, token: str) -> Any | HTTPValidationError | None:
        return await _unsubscribe.asyncio(client=self._client, slug=slug, token=token)

    async def update_status_page(self, page_id: int, *, body: StatusPageUpdate) -> HTTPValidationError | StatusPageResponse | None:
        return await _update_status_page.asyncio(client=self._client, page_id=page_id, body=body)

    async def verify_custom_domain(self, page_id: int) -> Any | HTTPValidationError | None:
        return await _verify_custom_domain.asyncio(client=self._client, page_id=page_id)
