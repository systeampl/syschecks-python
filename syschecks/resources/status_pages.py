"""Auto-generated resource facade. Do not edit by hand."""
from __future__ import annotations

from syschecks._sdk.models.chat_subscribers_out import ChatSubscribersOut
from syschecks._sdk.models.component_create import ComponentCreate
from syschecks._sdk.models.component_edit import ComponentEdit
from syschecks._sdk.models.component_order import ComponentOrder
from syschecks._sdk.models.group_create import GroupCreate
from syschecks._sdk.models.group_edit import GroupEdit
from syschecks._sdk.models.group_order import GroupOrder
from syschecks._sdk.models.http_validation_error import HTTPValidationError
from syschecks._sdk.models.incident_create import IncidentCreate
from syschecks._sdk.models.incident_edit import IncidentEdit
from syschecks._sdk.models.incident_update_create import IncidentUpdateCreate
from syschecks._sdk.models.maintenance_create import MaintenanceCreate
from syschecks._sdk.models.maintenance_edit import MaintenanceEdit
from syschecks._sdk.models.maintenance_update_create import MaintenanceUpdateCreate
from syschecks._sdk.models.status_page_create import StatusPageCreate
from syschecks._sdk.models.status_page_response import StatusPageResponse
from syschecks._sdk.models.status_page_update import StatusPageUpdate
from syschecks._sdk.types import UNSET
from syschecks._sdk.types import Unset
from typing import Any
from .._sdk.api.status_pages import add_status_page_incident_update as _add_status_page_incident_update
from .._sdk.api.status_pages import adopt_checks as _adopt_checks
from .._sdk.api.status_pages import create_announcement as _create_announcement
from .._sdk.api.status_pages import create_component as _create_component
from .._sdk.api.status_pages import create_group as _create_group
from .._sdk.api.status_pages import create_status_page as _create_status_page
from .._sdk.api.status_pages import create_status_page_incident as _create_status_page_incident
from .._sdk.api.status_pages import delete_announcement as _delete_announcement
from .._sdk.api.status_pages import delete_component as _delete_component
from .._sdk.api.status_pages import delete_group as _delete_group
from .._sdk.api.status_pages import delete_status_page as _delete_status_page
from .._sdk.api.status_pages import delete_status_page_incident as _delete_status_page_incident
from .._sdk.api.status_pages import edit_announcement as _edit_announcement
from .._sdk.api.status_pages import edit_component as _edit_component
from .._sdk.api.status_pages import edit_group as _edit_group
from .._sdk.api.status_pages import edit_status_page_incident as _edit_status_page_incident
from .._sdk.api.status_pages import get_domain_status as _get_domain_status
from .._sdk.api.status_pages import get_private_daily_status as _get_private_daily_status
from .._sdk.api.status_pages import get_private_incidents as _get_private_incidents
from .._sdk.api.status_pages import get_private_postmortem as _get_private_postmortem
from .._sdk.api.status_pages import get_private_postmortems as _get_private_postmortems
from .._sdk.api.status_pages import get_private_status_page as _get_private_status_page
from .._sdk.api.status_pages import get_private_uptime as _get_private_uptime
from .._sdk.api.status_pages import get_status_page as _get_status_page
from .._sdk.api.status_pages import list_agent_sources as _list_agent_sources
from .._sdk.api.status_pages import list_announcements as _list_announcements
from .._sdk.api.status_pages import list_chat_subscribers as _list_chat_subscribers
from .._sdk.api.status_pages import list_components as _list_components
from .._sdk.api.status_pages import list_page_maintenance as _list_page_maintenance
from .._sdk.api.status_pages import list_status_page_incidents as _list_status_page_incidents
from .._sdk.api.status_pages import list_status_pages as _list_status_pages
from .._sdk.api.status_pages import post_update as _post_update
from .._sdk.api.status_pages import remove_chat_subscriber as _remove_chat_subscriber
from .._sdk.api.status_pages import reorder_components as _reorder_components
from .._sdk.api.status_pages import reorder_groups as _reorder_groups
from .._sdk.api.status_pages import update_status_page as _update_status_page
from .._sdk.api.status_pages import verify_custom_domain as _verify_custom_domain


class StatusPages:
    def __init__(self, client) -> None:
        self._client = client

    def add_status_page_incident_update(self, page_id: int, incident_id: int, *, body: IncidentUpdateCreate) -> Any | HTTPValidationError | None:
        return _add_status_page_incident_update.sync(client=self._client, page_id=page_id, incident_id=incident_id, body=body)

    def adopt_checks(self, page_id: int) -> Any | HTTPValidationError | None:
        return _adopt_checks.sync(client=self._client, page_id=page_id)

    def create_announcement(self, page_id: int, *, body: MaintenanceCreate) -> Any | HTTPValidationError | None:
        return _create_announcement.sync(client=self._client, page_id=page_id, body=body)

    def create_component(self, page_id: int, *, body: ComponentCreate) -> Any | HTTPValidationError | None:
        return _create_component.sync(client=self._client, page_id=page_id, body=body)

    def create_group(self, page_id: int, *, body: GroupCreate) -> Any | HTTPValidationError | None:
        return _create_group.sync(client=self._client, page_id=page_id, body=body)

    def create_status_page(self, *, body: StatusPageCreate) -> HTTPValidationError | StatusPageResponse | None:
        return _create_status_page.sync(client=self._client, body=body)

    def create_status_page_incident(self, page_id: int, *, body: IncidentCreate) -> Any | HTTPValidationError | None:
        return _create_status_page_incident.sync(client=self._client, page_id=page_id, body=body)

    def delete_announcement(self, page_id: int, maintenance_id: int) -> Any | HTTPValidationError | None:
        return _delete_announcement.sync(client=self._client, page_id=page_id, maintenance_id=maintenance_id)

    def delete_component(self, page_id: int, component_id: int) -> Any | HTTPValidationError | None:
        return _delete_component.sync(client=self._client, page_id=page_id, component_id=component_id)

    def delete_group(self, page_id: int, group_id: int) -> Any | HTTPValidationError | None:
        return _delete_group.sync(client=self._client, page_id=page_id, group_id=group_id)

    def delete_status_page(self, page_id: int) -> Any | HTTPValidationError | None:
        return _delete_status_page.sync(client=self._client, page_id=page_id)

    def delete_status_page_incident(self, page_id: int, incident_id: int) -> Any | HTTPValidationError | None:
        return _delete_status_page_incident.sync(client=self._client, page_id=page_id, incident_id=incident_id)

    def edit_announcement(self, page_id: int, maintenance_id: int, *, body: MaintenanceEdit) -> Any | HTTPValidationError | None:
        return _edit_announcement.sync(client=self._client, page_id=page_id, maintenance_id=maintenance_id, body=body)

    def edit_component(self, page_id: int, component_id: int, *, body: ComponentEdit) -> Any | HTTPValidationError | None:
        return _edit_component.sync(client=self._client, page_id=page_id, component_id=component_id, body=body)

    def edit_group(self, page_id: int, group_id: int, *, body: GroupEdit) -> Any | HTTPValidationError | None:
        return _edit_group.sync(client=self._client, page_id=page_id, group_id=group_id, body=body)

    def edit_status_page_incident(self, page_id: int, incident_id: int, *, body: IncidentEdit) -> Any | HTTPValidationError | None:
        return _edit_status_page_incident.sync(client=self._client, page_id=page_id, incident_id=incident_id, body=body)

    def get_domain_status(self, page_id: int, *, check_live: bool | Unset = False) -> Any | HTTPValidationError | None:
        return _get_domain_status.sync(client=self._client, page_id=page_id, check_live=check_live)

    def get_private_daily_status(self, slug: str, *, days: int | Unset = 90) -> Any | HTTPValidationError | None:
        return _get_private_daily_status.sync(client=self._client, slug=slug, days=days)

    def get_private_incidents(self, slug: str, *, days: int | Unset = 30, day: str | Unset | None = UNSET) -> Any | HTTPValidationError | None:
        return _get_private_incidents.sync(client=self._client, slug=slug, days=days, day=day)

    def get_private_postmortem(self, slug: str, publication_id: int) -> Any | HTTPValidationError | None:
        return _get_private_postmortem.sync(client=self._client, slug=slug, publication_id=publication_id)

    def get_private_postmortems(self, slug: str) -> Any | HTTPValidationError | None:
        return _get_private_postmortems.sync(client=self._client, slug=slug)

    def get_private_status_page(self, slug: str) -> Any | HTTPValidationError | None:
        return _get_private_status_page.sync(client=self._client, slug=slug)

    def get_private_uptime(self, slug: str) -> Any | HTTPValidationError | None:
        return _get_private_uptime.sync(client=self._client, slug=slug)

    def get_status_page(self, page_id: int) -> HTTPValidationError | StatusPageResponse | None:
        return _get_status_page.sync(client=self._client, page_id=page_id)

    def list_agent_sources(self, page_id: int) -> Any | HTTPValidationError | None:
        return _list_agent_sources.sync(client=self._client, page_id=page_id)

    def list_announcements(self, page_id: int, *, state: str | Unset = 'all') -> Any | HTTPValidationError | None:
        return _list_announcements.sync(client=self._client, page_id=page_id, state=state)

    def list_chat_subscribers(self, page_id: int) -> ChatSubscribersOut | HTTPValidationError | None:
        return _list_chat_subscribers.sync(client=self._client, page_id=page_id)

    def list_components(self, page_id: int) -> Any | HTTPValidationError | None:
        return _list_components.sync(client=self._client, page_id=page_id)

    def list_page_maintenance(self, page_id: int) -> Any | HTTPValidationError | None:
        return _list_page_maintenance.sync(client=self._client, page_id=page_id)

    def list_status_page_incidents(self, page_id: int, *, state: str | Unset = 'all') -> Any | HTTPValidationError | None:
        return _list_status_page_incidents.sync(client=self._client, page_id=page_id, state=state)

    def list_status_pages(self, *, organization_id: int | Unset | None = UNSET) -> HTTPValidationError | list[StatusPageResponse] | None:
        return _list_status_pages.sync(client=self._client, organization_id=organization_id)

    def post_update(self, page_id: int, maintenance_id: int, *, body: MaintenanceUpdateCreate) -> Any | HTTPValidationError | None:
        return _post_update.sync(client=self._client, page_id=page_id, maintenance_id=maintenance_id, body=body)

    def remove_chat_subscriber(self, page_id: int, subscriber_id: int) -> Any | HTTPValidationError | None:
        return _remove_chat_subscriber.sync(client=self._client, page_id=page_id, subscriber_id=subscriber_id)

    def reorder_components(self, page_id: int, *, body: ComponentOrder) -> Any | HTTPValidationError | None:
        return _reorder_components.sync(client=self._client, page_id=page_id, body=body)

    def reorder_groups(self, page_id: int, *, body: GroupOrder) -> Any | HTTPValidationError | None:
        return _reorder_groups.sync(client=self._client, page_id=page_id, body=body)

    def update_status_page(self, page_id: int, *, body: StatusPageUpdate) -> HTTPValidationError | StatusPageResponse | None:
        return _update_status_page.sync(client=self._client, page_id=page_id, body=body)

    def verify_custom_domain(self, page_id: int, *, check_live: bool | Unset = False) -> Any | HTTPValidationError | None:
        return _verify_custom_domain.sync(client=self._client, page_id=page_id, check_live=check_live)


class AsyncStatusPages:
    def __init__(self, client) -> None:
        self._client = client

    async def add_status_page_incident_update(self, page_id: int, incident_id: int, *, body: IncidentUpdateCreate) -> Any | HTTPValidationError | None:
        return await _add_status_page_incident_update.asyncio(client=self._client, page_id=page_id, incident_id=incident_id, body=body)

    async def adopt_checks(self, page_id: int) -> Any | HTTPValidationError | None:
        return await _adopt_checks.asyncio(client=self._client, page_id=page_id)

    async def create_announcement(self, page_id: int, *, body: MaintenanceCreate) -> Any | HTTPValidationError | None:
        return await _create_announcement.asyncio(client=self._client, page_id=page_id, body=body)

    async def create_component(self, page_id: int, *, body: ComponentCreate) -> Any | HTTPValidationError | None:
        return await _create_component.asyncio(client=self._client, page_id=page_id, body=body)

    async def create_group(self, page_id: int, *, body: GroupCreate) -> Any | HTTPValidationError | None:
        return await _create_group.asyncio(client=self._client, page_id=page_id, body=body)

    async def create_status_page(self, *, body: StatusPageCreate) -> HTTPValidationError | StatusPageResponse | None:
        return await _create_status_page.asyncio(client=self._client, body=body)

    async def create_status_page_incident(self, page_id: int, *, body: IncidentCreate) -> Any | HTTPValidationError | None:
        return await _create_status_page_incident.asyncio(client=self._client, page_id=page_id, body=body)

    async def delete_announcement(self, page_id: int, maintenance_id: int) -> Any | HTTPValidationError | None:
        return await _delete_announcement.asyncio(client=self._client, page_id=page_id, maintenance_id=maintenance_id)

    async def delete_component(self, page_id: int, component_id: int) -> Any | HTTPValidationError | None:
        return await _delete_component.asyncio(client=self._client, page_id=page_id, component_id=component_id)

    async def delete_group(self, page_id: int, group_id: int) -> Any | HTTPValidationError | None:
        return await _delete_group.asyncio(client=self._client, page_id=page_id, group_id=group_id)

    async def delete_status_page(self, page_id: int) -> Any | HTTPValidationError | None:
        return await _delete_status_page.asyncio(client=self._client, page_id=page_id)

    async def delete_status_page_incident(self, page_id: int, incident_id: int) -> Any | HTTPValidationError | None:
        return await _delete_status_page_incident.asyncio(client=self._client, page_id=page_id, incident_id=incident_id)

    async def edit_announcement(self, page_id: int, maintenance_id: int, *, body: MaintenanceEdit) -> Any | HTTPValidationError | None:
        return await _edit_announcement.asyncio(client=self._client, page_id=page_id, maintenance_id=maintenance_id, body=body)

    async def edit_component(self, page_id: int, component_id: int, *, body: ComponentEdit) -> Any | HTTPValidationError | None:
        return await _edit_component.asyncio(client=self._client, page_id=page_id, component_id=component_id, body=body)

    async def edit_group(self, page_id: int, group_id: int, *, body: GroupEdit) -> Any | HTTPValidationError | None:
        return await _edit_group.asyncio(client=self._client, page_id=page_id, group_id=group_id, body=body)

    async def edit_status_page_incident(self, page_id: int, incident_id: int, *, body: IncidentEdit) -> Any | HTTPValidationError | None:
        return await _edit_status_page_incident.asyncio(client=self._client, page_id=page_id, incident_id=incident_id, body=body)

    async def get_domain_status(self, page_id: int, *, check_live: bool | Unset = False) -> Any | HTTPValidationError | None:
        return await _get_domain_status.asyncio(client=self._client, page_id=page_id, check_live=check_live)

    async def get_private_daily_status(self, slug: str, *, days: int | Unset = 90) -> Any | HTTPValidationError | None:
        return await _get_private_daily_status.asyncio(client=self._client, slug=slug, days=days)

    async def get_private_incidents(self, slug: str, *, days: int | Unset = 30, day: str | Unset | None = UNSET) -> Any | HTTPValidationError | None:
        return await _get_private_incidents.asyncio(client=self._client, slug=slug, days=days, day=day)

    async def get_private_postmortem(self, slug: str, publication_id: int) -> Any | HTTPValidationError | None:
        return await _get_private_postmortem.asyncio(client=self._client, slug=slug, publication_id=publication_id)

    async def get_private_postmortems(self, slug: str) -> Any | HTTPValidationError | None:
        return await _get_private_postmortems.asyncio(client=self._client, slug=slug)

    async def get_private_status_page(self, slug: str) -> Any | HTTPValidationError | None:
        return await _get_private_status_page.asyncio(client=self._client, slug=slug)

    async def get_private_uptime(self, slug: str) -> Any | HTTPValidationError | None:
        return await _get_private_uptime.asyncio(client=self._client, slug=slug)

    async def get_status_page(self, page_id: int) -> HTTPValidationError | StatusPageResponse | None:
        return await _get_status_page.asyncio(client=self._client, page_id=page_id)

    async def list_agent_sources(self, page_id: int) -> Any | HTTPValidationError | None:
        return await _list_agent_sources.asyncio(client=self._client, page_id=page_id)

    async def list_announcements(self, page_id: int, *, state: str | Unset = 'all') -> Any | HTTPValidationError | None:
        return await _list_announcements.asyncio(client=self._client, page_id=page_id, state=state)

    async def list_chat_subscribers(self, page_id: int) -> ChatSubscribersOut | HTTPValidationError | None:
        return await _list_chat_subscribers.asyncio(client=self._client, page_id=page_id)

    async def list_components(self, page_id: int) -> Any | HTTPValidationError | None:
        return await _list_components.asyncio(client=self._client, page_id=page_id)

    async def list_page_maintenance(self, page_id: int) -> Any | HTTPValidationError | None:
        return await _list_page_maintenance.asyncio(client=self._client, page_id=page_id)

    async def list_status_page_incidents(self, page_id: int, *, state: str | Unset = 'all') -> Any | HTTPValidationError | None:
        return await _list_status_page_incidents.asyncio(client=self._client, page_id=page_id, state=state)

    async def list_status_pages(self, *, organization_id: int | Unset | None = UNSET) -> HTTPValidationError | list[StatusPageResponse] | None:
        return await _list_status_pages.asyncio(client=self._client, organization_id=organization_id)

    async def post_update(self, page_id: int, maintenance_id: int, *, body: MaintenanceUpdateCreate) -> Any | HTTPValidationError | None:
        return await _post_update.asyncio(client=self._client, page_id=page_id, maintenance_id=maintenance_id, body=body)

    async def remove_chat_subscriber(self, page_id: int, subscriber_id: int) -> Any | HTTPValidationError | None:
        return await _remove_chat_subscriber.asyncio(client=self._client, page_id=page_id, subscriber_id=subscriber_id)

    async def reorder_components(self, page_id: int, *, body: ComponentOrder) -> Any | HTTPValidationError | None:
        return await _reorder_components.asyncio(client=self._client, page_id=page_id, body=body)

    async def reorder_groups(self, page_id: int, *, body: GroupOrder) -> Any | HTTPValidationError | None:
        return await _reorder_groups.asyncio(client=self._client, page_id=page_id, body=body)

    async def update_status_page(self, page_id: int, *, body: StatusPageUpdate) -> HTTPValidationError | StatusPageResponse | None:
        return await _update_status_page.asyncio(client=self._client, page_id=page_id, body=body)

    async def verify_custom_domain(self, page_id: int, *, check_live: bool | Unset = False) -> Any | HTTPValidationError | None:
        return await _verify_custom_domain.asyncio(client=self._client, page_id=page_id, check_live=check_live)
