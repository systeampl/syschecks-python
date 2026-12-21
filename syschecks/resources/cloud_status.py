"""Auto-generated resource facade. Do not edit by hand."""
from __future__ import annotations

from syschecks._sdk.models.cloud_provider_status_item import CloudProviderStatusItem
from syschecks._sdk.models.cloud_status_history_response import CloudStatusHistoryResponse
from syschecks._sdk.models.cloud_subscription_upsert import CloudSubscriptionUpsert
from syschecks._sdk.models.custom_status_page_create import CustomStatusPageCreate
from syschecks._sdk.models.custom_status_page_update import CustomStatusPageUpdate
from syschecks._sdk.models.early_warnings_response import EarlyWarningsResponse
from syschecks._sdk.models.http_validation_error import HTTPValidationError
from syschecks._sdk.types import Unset
from typing import Any
from .._sdk.api.cloud_status import create_custom_status_page as _create_custom_status_page
from .._sdk.api.cloud_status import delete_cloud_subscription as _delete_cloud_subscription
from .._sdk.api.cloud_status import delete_custom_status_page as _delete_custom_status_page
from .._sdk.api.cloud_status import get_check_cloud_context as _get_check_cloud_context
from .._sdk.api.cloud_status import get_cloud_correlation as _get_cloud_correlation
from .._sdk.api.cloud_status import get_cloud_status_detail as _get_cloud_status_detail
from .._sdk.api.cloud_status import get_cloud_status_history as _get_cloud_status_history
from .._sdk.api.cloud_status import get_early_warnings as _get_early_warnings
from .._sdk.api.cloud_status import list_cloud_statuses as _list_cloud_statuses
from .._sdk.api.cloud_status import list_cloud_subscriptions as _list_cloud_subscriptions
from .._sdk.api.cloud_status import list_custom_status_pages as _list_custom_status_pages
from .._sdk.api.cloud_status import test_custom_status_page as _test_custom_status_page
from .._sdk.api.cloud_status import update_custom_status_page as _update_custom_status_page
from .._sdk.api.cloud_status import upsert_cloud_subscription as _upsert_cloud_subscription


class CloudStatus:
    def __init__(self, client) -> None:
        self._client = client

    def create_custom_status_page(self, org_id: int, *, body: CustomStatusPageCreate) -> Any | HTTPValidationError | None:
        return _create_custom_status_page.sync(client=self._client, org_id=org_id, body=body)

    def delete_cloud_subscription(self, org_id: int, provider: str) -> Any | HTTPValidationError | None:
        return _delete_cloud_subscription.sync(client=self._client, org_id=org_id, provider=provider)

    def delete_custom_status_page(self, org_id: int, page_id: int) -> Any | HTTPValidationError | None:
        return _delete_custom_status_page.sync(client=self._client, org_id=org_id, page_id=page_id)

    def get_check_cloud_context(self, check_id: int) -> Any | HTTPValidationError | None:
        return _get_check_cloud_context.sync(client=self._client, check_id=check_id)

    def get_cloud_correlation(self, org_id: int) -> Any | HTTPValidationError | None:
        return _get_cloud_correlation.sync(client=self._client, org_id=org_id)

    def get_cloud_status_detail(self, provider: str) -> Any | HTTPValidationError | None:
        return _get_cloud_status_detail.sync(client=self._client, provider=provider)

    def get_cloud_status_history(self, provider: str, *, days: int | Unset = 30) -> CloudStatusHistoryResponse | HTTPValidationError | None:
        return _get_cloud_status_history.sync(client=self._client, provider=provider, days=days)

    def get_early_warnings(self) -> EarlyWarningsResponse | None:
        return _get_early_warnings.sync(client=self._client)

    def list_cloud_statuses(self) -> list[CloudProviderStatusItem] | None:
        return _list_cloud_statuses.sync(client=self._client)

    def list_cloud_subscriptions(self, org_id: int) -> Any | HTTPValidationError | None:
        return _list_cloud_subscriptions.sync(client=self._client, org_id=org_id)

    def list_custom_status_pages(self, org_id: int) -> Any | HTTPValidationError | None:
        return _list_custom_status_pages.sync(client=self._client, org_id=org_id)

    def test_custom_status_page(self, org_id: int, page_id: int) -> Any | HTTPValidationError | None:
        return _test_custom_status_page.sync(client=self._client, org_id=org_id, page_id=page_id)

    def update_custom_status_page(self, org_id: int, page_id: int, *, body: CustomStatusPageUpdate) -> Any | HTTPValidationError | None:
        return _update_custom_status_page.sync(client=self._client, org_id=org_id, page_id=page_id, body=body)

    def upsert_cloud_subscription(self, org_id: int, *, body: CloudSubscriptionUpsert) -> Any | HTTPValidationError | None:
        return _upsert_cloud_subscription.sync(client=self._client, org_id=org_id, body=body)


class AsyncCloudStatus:
    def __init__(self, client) -> None:
        self._client = client

    async def create_custom_status_page(self, org_id: int, *, body: CustomStatusPageCreate) -> Any | HTTPValidationError | None:
        return await _create_custom_status_page.asyncio(client=self._client, org_id=org_id, body=body)

    async def delete_cloud_subscription(self, org_id: int, provider: str) -> Any | HTTPValidationError | None:
        return await _delete_cloud_subscription.asyncio(client=self._client, org_id=org_id, provider=provider)

    async def delete_custom_status_page(self, org_id: int, page_id: int) -> Any | HTTPValidationError | None:
        return await _delete_custom_status_page.asyncio(client=self._client, org_id=org_id, page_id=page_id)

    async def get_check_cloud_context(self, check_id: int) -> Any | HTTPValidationError | None:
        return await _get_check_cloud_context.asyncio(client=self._client, check_id=check_id)

    async def get_cloud_correlation(self, org_id: int) -> Any | HTTPValidationError | None:
        return await _get_cloud_correlation.asyncio(client=self._client, org_id=org_id)

    async def get_cloud_status_detail(self, provider: str) -> Any | HTTPValidationError | None:
        return await _get_cloud_status_detail.asyncio(client=self._client, provider=provider)

    async def get_cloud_status_history(self, provider: str, *, days: int | Unset = 30) -> CloudStatusHistoryResponse | HTTPValidationError | None:
        return await _get_cloud_status_history.asyncio(client=self._client, provider=provider, days=days)

    async def get_early_warnings(self) -> EarlyWarningsResponse | None:
        return await _get_early_warnings.asyncio(client=self._client)

    async def list_cloud_statuses(self) -> list[CloudProviderStatusItem] | None:
        return await _list_cloud_statuses.asyncio(client=self._client)

    async def list_cloud_subscriptions(self, org_id: int) -> Any | HTTPValidationError | None:
        return await _list_cloud_subscriptions.asyncio(client=self._client, org_id=org_id)

    async def list_custom_status_pages(self, org_id: int) -> Any | HTTPValidationError | None:
        return await _list_custom_status_pages.asyncio(client=self._client, org_id=org_id)

    async def test_custom_status_page(self, org_id: int, page_id: int) -> Any | HTTPValidationError | None:
        return await _test_custom_status_page.asyncio(client=self._client, org_id=org_id, page_id=page_id)

    async def update_custom_status_page(self, org_id: int, page_id: int, *, body: CustomStatusPageUpdate) -> Any | HTTPValidationError | None:
        return await _update_custom_status_page.asyncio(client=self._client, org_id=org_id, page_id=page_id, body=body)

    async def upsert_cloud_subscription(self, org_id: int, *, body: CloudSubscriptionUpsert) -> Any | HTTPValidationError | None:
        return await _upsert_cloud_subscription.asyncio(client=self._client, org_id=org_id, body=body)
