"""Auto-generated resource facade. Do not edit by hand."""
from __future__ import annotations

from syschecks._sdk.models.action_item_update import ActionItemUpdate
from syschecks._sdk.models.http_validation_error import HTTPValidationError
from syschecks._sdk.models.jira_ticket_create import JiraTicketCreate
from syschecks._sdk.types import UNSET
from syschecks._sdk.types import Unset
from typing import Any
from .._sdk.api.action_items import create_jira_ticket as _create_jira_ticket
from .._sdk.api.action_items import get_action_items_summary as _get_action_items_summary
from .._sdk.api.action_items import list_action_items as _list_action_items
from .._sdk.api.action_items import update_action_item as _update_action_item


class ActionItems:
    def __init__(self, client) -> None:
        self._client = client

    def create_jira_ticket(self, org_id: int, item_id: int, *, body: JiraTicketCreate) -> Any | HTTPValidationError | None:
        return _create_jira_ticket.sync(client=self._client, org_id=org_id, item_id=item_id, body=body)

    def get_action_items_summary(self, org_id: int) -> Any | HTTPValidationError | None:
        return _get_action_items_summary.sync(client=self._client, org_id=org_id)

    def list_action_items(self, org_id: int, *, status: str | Unset | None = UNSET, assignee_user_id: int | Unset | None = UNSET, priority: str | Unset | None = UNSET, postmortem_id: int | Unset | None = UNSET, page: int | Unset = 1, per_page: int | Unset = 50) -> Any | HTTPValidationError | None:
        return _list_action_items.sync(client=self._client, org_id=org_id, status=status, assignee_user_id=assignee_user_id, priority=priority, postmortem_id=postmortem_id, page=page, per_page=per_page)

    def update_action_item(self, org_id: int, item_id: int, *, body: ActionItemUpdate) -> Any | HTTPValidationError | None:
        return _update_action_item.sync(client=self._client, org_id=org_id, item_id=item_id, body=body)


class AsyncActionItems:
    def __init__(self, client) -> None:
        self._client = client

    async def create_jira_ticket(self, org_id: int, item_id: int, *, body: JiraTicketCreate) -> Any | HTTPValidationError | None:
        return await _create_jira_ticket.asyncio(client=self._client, org_id=org_id, item_id=item_id, body=body)

    async def get_action_items_summary(self, org_id: int) -> Any | HTTPValidationError | None:
        return await _get_action_items_summary.asyncio(client=self._client, org_id=org_id)

    async def list_action_items(self, org_id: int, *, status: str | Unset | None = UNSET, assignee_user_id: int | Unset | None = UNSET, priority: str | Unset | None = UNSET, postmortem_id: int | Unset | None = UNSET, page: int | Unset = 1, per_page: int | Unset = 50) -> Any | HTTPValidationError | None:
        return await _list_action_items.asyncio(client=self._client, org_id=org_id, status=status, assignee_user_id=assignee_user_id, priority=priority, postmortem_id=postmortem_id, page=page, per_page=per_page)

    async def update_action_item(self, org_id: int, item_id: int, *, body: ActionItemUpdate) -> Any | HTTPValidationError | None:
        return await _update_action_item.asyncio(client=self._client, org_id=org_id, item_id=item_id, body=body)
