"""Auto-generated resource facade. Do not edit by hand."""
from __future__ import annotations

from syschecks._sdk.models.http_validation_error import HTTPValidationError
from syschecks._sdk.models.manual_execute_request import ManualExecuteRequest
from syschecks._sdk.models.playbook_create import PlaybookCreate
from syschecks._sdk.models.playbook_response import PlaybookResponse
from syschecks._sdk.models.playbook_update import PlaybookUpdate
from syschecks._sdk.types import UNSET
from syschecks._sdk.types import Unset
from typing import Any
from .._sdk.api.playbooks import cancel_execution as _cancel_execution
from .._sdk.api.playbooks import complete_manual_step as _complete_manual_step
from .._sdk.api.playbooks import create_playbook as _create_playbook
from .._sdk.api.playbooks import delete_playbook as _delete_playbook
from .._sdk.api.playbooks import duplicate_playbook as _duplicate_playbook
from .._sdk.api.playbooks import execute_playbook as _execute_playbook
from .._sdk.api.playbooks import get_execution as _get_execution
from .._sdk.api.playbooks import get_playbook as _get_playbook
from .._sdk.api.playbooks import list_executions as _list_executions
from .._sdk.api.playbooks import list_playbooks as _list_playbooks
from .._sdk.api.playbooks import update_playbook as _update_playbook


class Playbooks:
    def __init__(self, client) -> None:
        self._client = client

    def cancel_execution(self, org_id: int, execution_id: int) -> Any | HTTPValidationError | None:
        return _cancel_execution.sync(client=self._client, org_id=org_id, execution_id=execution_id)

    def complete_manual_step(self, org_id: int, execution_id: int, step_order: int) -> Any | HTTPValidationError | None:
        return _complete_manual_step.sync(client=self._client, org_id=org_id, execution_id=execution_id, step_order=step_order)

    def create_playbook(self, org_id: int, *, body: PlaybookCreate) -> HTTPValidationError | PlaybookResponse | None:
        return _create_playbook.sync(client=self._client, org_id=org_id, body=body)

    def delete_playbook(self, org_id: int, playbook_id: int) -> Any | HTTPValidationError | None:
        return _delete_playbook.sync(client=self._client, org_id=org_id, playbook_id=playbook_id)

    def duplicate_playbook(self, org_id: int, playbook_id: int) -> HTTPValidationError | PlaybookResponse | None:
        return _duplicate_playbook.sync(client=self._client, org_id=org_id, playbook_id=playbook_id)

    def execute_playbook(self, org_id: int, playbook_id: int, *, body: ManualExecuteRequest) -> Any | HTTPValidationError | None:
        return _execute_playbook.sync(client=self._client, org_id=org_id, playbook_id=playbook_id, body=body)

    def get_execution(self, org_id: int, execution_id: int) -> Any | HTTPValidationError | None:
        return _get_execution.sync(client=self._client, org_id=org_id, execution_id=execution_id)

    def get_playbook(self, org_id: int, playbook_id: int) -> HTTPValidationError | PlaybookResponse | None:
        return _get_playbook.sync(client=self._client, org_id=org_id, playbook_id=playbook_id)

    def list_executions(self, org_id: int, *, playbook_id: int | Unset | None = UNSET, status: str | Unset | None = UNSET, incident_type: str | Unset | None = UNSET, incident_ref_id: int | Unset | None = UNSET, limit: int | Unset = 50, offset: int | Unset = 0) -> Any | HTTPValidationError | None:
        return _list_executions.sync(client=self._client, org_id=org_id, playbook_id=playbook_id, status=status, incident_type=incident_type, incident_ref_id=incident_ref_id, limit=limit, offset=offset)

    def list_playbooks(self, org_id: int, *, is_active: bool | Unset | None = UNSET, trigger_type: str | Unset | None = UNSET, service_id: int | Unset | None = UNSET) -> HTTPValidationError | list[PlaybookResponse] | None:
        return _list_playbooks.sync(client=self._client, org_id=org_id, is_active=is_active, trigger_type=trigger_type, service_id=service_id)

    def update_playbook(self, org_id: int, playbook_id: int, *, body: PlaybookUpdate) -> HTTPValidationError | PlaybookResponse | None:
        return _update_playbook.sync(client=self._client, org_id=org_id, playbook_id=playbook_id, body=body)


class AsyncPlaybooks:
    def __init__(self, client) -> None:
        self._client = client

    async def cancel_execution(self, org_id: int, execution_id: int) -> Any | HTTPValidationError | None:
        return await _cancel_execution.asyncio(client=self._client, org_id=org_id, execution_id=execution_id)

    async def complete_manual_step(self, org_id: int, execution_id: int, step_order: int) -> Any | HTTPValidationError | None:
        return await _complete_manual_step.asyncio(client=self._client, org_id=org_id, execution_id=execution_id, step_order=step_order)

    async def create_playbook(self, org_id: int, *, body: PlaybookCreate) -> HTTPValidationError | PlaybookResponse | None:
        return await _create_playbook.asyncio(client=self._client, org_id=org_id, body=body)

    async def delete_playbook(self, org_id: int, playbook_id: int) -> Any | HTTPValidationError | None:
        return await _delete_playbook.asyncio(client=self._client, org_id=org_id, playbook_id=playbook_id)

    async def duplicate_playbook(self, org_id: int, playbook_id: int) -> HTTPValidationError | PlaybookResponse | None:
        return await _duplicate_playbook.asyncio(client=self._client, org_id=org_id, playbook_id=playbook_id)

    async def execute_playbook(self, org_id: int, playbook_id: int, *, body: ManualExecuteRequest) -> Any | HTTPValidationError | None:
        return await _execute_playbook.asyncio(client=self._client, org_id=org_id, playbook_id=playbook_id, body=body)

    async def get_execution(self, org_id: int, execution_id: int) -> Any | HTTPValidationError | None:
        return await _get_execution.asyncio(client=self._client, org_id=org_id, execution_id=execution_id)

    async def get_playbook(self, org_id: int, playbook_id: int) -> HTTPValidationError | PlaybookResponse | None:
        return await _get_playbook.asyncio(client=self._client, org_id=org_id, playbook_id=playbook_id)

    async def list_executions(self, org_id: int, *, playbook_id: int | Unset | None = UNSET, status: str | Unset | None = UNSET, incident_type: str | Unset | None = UNSET, incident_ref_id: int | Unset | None = UNSET, limit: int | Unset = 50, offset: int | Unset = 0) -> Any | HTTPValidationError | None:
        return await _list_executions.asyncio(client=self._client, org_id=org_id, playbook_id=playbook_id, status=status, incident_type=incident_type, incident_ref_id=incident_ref_id, limit=limit, offset=offset)

    async def list_playbooks(self, org_id: int, *, is_active: bool | Unset | None = UNSET, trigger_type: str | Unset | None = UNSET, service_id: int | Unset | None = UNSET) -> HTTPValidationError | list[PlaybookResponse] | None:
        return await _list_playbooks.asyncio(client=self._client, org_id=org_id, is_active=is_active, trigger_type=trigger_type, service_id=service_id)

    async def update_playbook(self, org_id: int, playbook_id: int, *, body: PlaybookUpdate) -> HTTPValidationError | PlaybookResponse | None:
        return await _update_playbook.asyncio(client=self._client, org_id=org_id, playbook_id=playbook_id, body=body)
