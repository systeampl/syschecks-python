"""Auto-generated resource facade. Do not edit by hand."""
from __future__ import annotations

from syschecks._sdk.models.cover_request_create import CoverRequestCreate
from syschecks._sdk.models.escalation_policy_create import EscalationPolicyCreate
from syschecks._sdk.models.escalation_policy_response import EscalationPolicyResponse
from syschecks._sdk.models.escalation_policy_update import EscalationPolicyUpdate
from syschecks._sdk.models.http_validation_error import HTTPValidationError
from syschecks._sdk.models.layer_create import LayerCreate
from syschecks._sdk.models.layer_update import LayerUpdate
from syschecks._sdk.models.oncall_schedule_response import OncallScheduleResponse
from syschecks._sdk.models.override_create import OverrideCreate
from syschecks._sdk.models.schedule_create import ScheduleCreate
from syschecks._sdk.models.schedule_update import ScheduleUpdate
from syschecks._sdk.types import UNSET
from syschecks._sdk.types import Unset
from typing import Any
from .._sdk.api.oncall import accept_cover_request as _accept_cover_request
from .._sdk.api.oncall import create_cover_request as _create_cover_request
from .._sdk.api.oncall import create_layer as _create_layer
from .._sdk.api.oncall import create_override as _create_override
from .._sdk.api.oncall import create_policy as _create_policy
from .._sdk.api.oncall import create_schedule as _create_schedule
from .._sdk.api.oncall import decline_cover_request as _decline_cover_request
from .._sdk.api.oncall import delete_layer as _delete_layer
from .._sdk.api.oncall import delete_override as _delete_override
from .._sdk.api.oncall import delete_policy as _delete_policy
from .._sdk.api.oncall import delete_schedule as _delete_schedule
from .._sdk.api.oncall import get_current_oncall as _get_current_oncall
from .._sdk.api.oncall import get_oncall_handoff as _get_oncall_handoff
from .._sdk.api.oncall import get_oncall_health as _get_oncall_health
from .._sdk.api.oncall import get_policy as _get_policy
from .._sdk.api.oncall import get_schedule as _get_schedule
from .._sdk.api.oncall import get_schedule_contacts as _get_schedule_contacts
from .._sdk.api.oncall import get_schedule_quality as _get_schedule_quality
from .._sdk.api.oncall import get_schedule_timeline as _get_schedule_timeline
from .._sdk.api.oncall import list_cover_requests as _list_cover_requests
from .._sdk.api.oncall import list_policies as _list_policies
from .._sdk.api.oncall import list_schedules as _list_schedules
from .._sdk.api.oncall import mark_unavailable as _mark_unavailable
from .._sdk.api.oncall import update_layer as _update_layer
from .._sdk.api.oncall import update_policy as _update_policy
from .._sdk.api.oncall import update_schedule as _update_schedule


class Oncall:
    def __init__(self, client) -> None:
        self._client = client

    def accept_cover_request(self, org_id: int, cr_id: int) -> Any | HTTPValidationError | None:
        return _accept_cover_request.sync(client=self._client, org_id=org_id, cr_id=cr_id)

    def create_cover_request(self, org_id: int, schedule_id: int, *, body: CoverRequestCreate) -> Any | HTTPValidationError | None:
        return _create_cover_request.sync(client=self._client, org_id=org_id, schedule_id=schedule_id, body=body)

    def create_layer(self, org_id: int, schedule_id: int, *, body: LayerCreate) -> Any | HTTPValidationError | None:
        return _create_layer.sync(client=self._client, org_id=org_id, schedule_id=schedule_id, body=body)

    def create_override(self, org_id: int, schedule_id: int, *, body: OverrideCreate) -> Any | HTTPValidationError | None:
        return _create_override.sync(client=self._client, org_id=org_id, schedule_id=schedule_id, body=body)

    def create_policy(self, org_id: int, *, body: EscalationPolicyCreate) -> EscalationPolicyResponse | HTTPValidationError | None:
        return _create_policy.sync(client=self._client, org_id=org_id, body=body)

    def create_schedule(self, org_id: int, *, body: ScheduleCreate) -> HTTPValidationError | OncallScheduleResponse | None:
        return _create_schedule.sync(client=self._client, org_id=org_id, body=body)

    def decline_cover_request(self, org_id: int, cr_id: int) -> Any | HTTPValidationError | None:
        return _decline_cover_request.sync(client=self._client, org_id=org_id, cr_id=cr_id)

    def delete_layer(self, org_id: int, schedule_id: int, layer_id: int) -> Any | HTTPValidationError | None:
        return _delete_layer.sync(client=self._client, org_id=org_id, schedule_id=schedule_id, layer_id=layer_id)

    def delete_override(self, org_id: int, override_id: int) -> Any | HTTPValidationError | None:
        return _delete_override.sync(client=self._client, org_id=org_id, override_id=override_id)

    def delete_policy(self, org_id: int, policy_id: int) -> Any | HTTPValidationError | None:
        return _delete_policy.sync(client=self._client, org_id=org_id, policy_id=policy_id)

    def delete_schedule(self, org_id: int, schedule_id: int) -> Any | HTTPValidationError | None:
        return _delete_schedule.sync(client=self._client, org_id=org_id, schedule_id=schedule_id)

    def get_current_oncall(self, org_id: int, schedule_id: int) -> Any | HTTPValidationError | None:
        return _get_current_oncall.sync(client=self._client, org_id=org_id, schedule_id=schedule_id)

    def get_oncall_handoff(self, org_id: int) -> Any | HTTPValidationError | None:
        return _get_oncall_handoff.sync(client=self._client, org_id=org_id)

    def get_oncall_health(self, org_id: int, *, period_days: int | Unset = 30, compare: bool | Unset = True) -> Any | HTTPValidationError | None:
        return _get_oncall_health.sync(client=self._client, org_id=org_id, period_days=period_days, compare=compare)

    def get_policy(self, org_id: int, policy_id: int) -> EscalationPolicyResponse | HTTPValidationError | None:
        return _get_policy.sync(client=self._client, org_id=org_id, policy_id=policy_id)

    def get_schedule(self, org_id: int, schedule_id: int) -> HTTPValidationError | OncallScheduleResponse | None:
        return _get_schedule.sync(client=self._client, org_id=org_id, schedule_id=schedule_id)

    def get_schedule_contacts(self, org_id: int, schedule_id: int) -> Any | HTTPValidationError | None:
        return _get_schedule_contacts.sync(client=self._client, org_id=org_id, schedule_id=schedule_id)

    def get_schedule_quality(self, org_id: int, schedule_id: int) -> Any | HTTPValidationError | None:
        return _get_schedule_quality.sync(client=self._client, org_id=org_id, schedule_id=schedule_id)

    def get_schedule_timeline(self, org_id: int, schedule_id: int, *, start: str | Unset | None = UNSET, end: str | Unset | None = UNSET) -> Any | HTTPValidationError | None:
        return _get_schedule_timeline.sync(client=self._client, org_id=org_id, schedule_id=schedule_id, start=start, end=end)

    def list_cover_requests(self, org_id: int, schedule_id: int) -> Any | HTTPValidationError | None:
        return _list_cover_requests.sync(client=self._client, org_id=org_id, schedule_id=schedule_id)

    def list_policies(self, org_id: int, *, team_id: int | Unset | None = UNSET) -> HTTPValidationError | list[EscalationPolicyResponse] | None:
        return _list_policies.sync(client=self._client, org_id=org_id, team_id=team_id)

    def list_schedules(self, org_id: int, *, team_id: int | Unset | None = UNSET) -> HTTPValidationError | list[OncallScheduleResponse] | None:
        return _list_schedules.sync(client=self._client, org_id=org_id, team_id=team_id)

    def mark_unavailable(self, org_id: int, schedule_id: int) -> Any | HTTPValidationError | None:
        return _mark_unavailable.sync(client=self._client, org_id=org_id, schedule_id=schedule_id)

    def update_layer(self, org_id: int, schedule_id: int, layer_id: int, *, body: LayerUpdate) -> Any | HTTPValidationError | None:
        return _update_layer.sync(client=self._client, org_id=org_id, schedule_id=schedule_id, layer_id=layer_id, body=body)

    def update_policy(self, org_id: int, policy_id: int, *, body: EscalationPolicyUpdate) -> EscalationPolicyResponse | HTTPValidationError | None:
        return _update_policy.sync(client=self._client, org_id=org_id, policy_id=policy_id, body=body)

    def update_schedule(self, org_id: int, schedule_id: int, *, body: ScheduleUpdate) -> HTTPValidationError | OncallScheduleResponse | None:
        return _update_schedule.sync(client=self._client, org_id=org_id, schedule_id=schedule_id, body=body)


class AsyncOncall:
    def __init__(self, client) -> None:
        self._client = client

    async def accept_cover_request(self, org_id: int, cr_id: int) -> Any | HTTPValidationError | None:
        return await _accept_cover_request.asyncio(client=self._client, org_id=org_id, cr_id=cr_id)

    async def create_cover_request(self, org_id: int, schedule_id: int, *, body: CoverRequestCreate) -> Any | HTTPValidationError | None:
        return await _create_cover_request.asyncio(client=self._client, org_id=org_id, schedule_id=schedule_id, body=body)

    async def create_layer(self, org_id: int, schedule_id: int, *, body: LayerCreate) -> Any | HTTPValidationError | None:
        return await _create_layer.asyncio(client=self._client, org_id=org_id, schedule_id=schedule_id, body=body)

    async def create_override(self, org_id: int, schedule_id: int, *, body: OverrideCreate) -> Any | HTTPValidationError | None:
        return await _create_override.asyncio(client=self._client, org_id=org_id, schedule_id=schedule_id, body=body)

    async def create_policy(self, org_id: int, *, body: EscalationPolicyCreate) -> EscalationPolicyResponse | HTTPValidationError | None:
        return await _create_policy.asyncio(client=self._client, org_id=org_id, body=body)

    async def create_schedule(self, org_id: int, *, body: ScheduleCreate) -> HTTPValidationError | OncallScheduleResponse | None:
        return await _create_schedule.asyncio(client=self._client, org_id=org_id, body=body)

    async def decline_cover_request(self, org_id: int, cr_id: int) -> Any | HTTPValidationError | None:
        return await _decline_cover_request.asyncio(client=self._client, org_id=org_id, cr_id=cr_id)

    async def delete_layer(self, org_id: int, schedule_id: int, layer_id: int) -> Any | HTTPValidationError | None:
        return await _delete_layer.asyncio(client=self._client, org_id=org_id, schedule_id=schedule_id, layer_id=layer_id)

    async def delete_override(self, org_id: int, override_id: int) -> Any | HTTPValidationError | None:
        return await _delete_override.asyncio(client=self._client, org_id=org_id, override_id=override_id)

    async def delete_policy(self, org_id: int, policy_id: int) -> Any | HTTPValidationError | None:
        return await _delete_policy.asyncio(client=self._client, org_id=org_id, policy_id=policy_id)

    async def delete_schedule(self, org_id: int, schedule_id: int) -> Any | HTTPValidationError | None:
        return await _delete_schedule.asyncio(client=self._client, org_id=org_id, schedule_id=schedule_id)

    async def get_current_oncall(self, org_id: int, schedule_id: int) -> Any | HTTPValidationError | None:
        return await _get_current_oncall.asyncio(client=self._client, org_id=org_id, schedule_id=schedule_id)

    async def get_oncall_handoff(self, org_id: int) -> Any | HTTPValidationError | None:
        return await _get_oncall_handoff.asyncio(client=self._client, org_id=org_id)

    async def get_oncall_health(self, org_id: int, *, period_days: int | Unset = 30, compare: bool | Unset = True) -> Any | HTTPValidationError | None:
        return await _get_oncall_health.asyncio(client=self._client, org_id=org_id, period_days=period_days, compare=compare)

    async def get_policy(self, org_id: int, policy_id: int) -> EscalationPolicyResponse | HTTPValidationError | None:
        return await _get_policy.asyncio(client=self._client, org_id=org_id, policy_id=policy_id)

    async def get_schedule(self, org_id: int, schedule_id: int) -> HTTPValidationError | OncallScheduleResponse | None:
        return await _get_schedule.asyncio(client=self._client, org_id=org_id, schedule_id=schedule_id)

    async def get_schedule_contacts(self, org_id: int, schedule_id: int) -> Any | HTTPValidationError | None:
        return await _get_schedule_contacts.asyncio(client=self._client, org_id=org_id, schedule_id=schedule_id)

    async def get_schedule_quality(self, org_id: int, schedule_id: int) -> Any | HTTPValidationError | None:
        return await _get_schedule_quality.asyncio(client=self._client, org_id=org_id, schedule_id=schedule_id)

    async def get_schedule_timeline(self, org_id: int, schedule_id: int, *, start: str | Unset | None = UNSET, end: str | Unset | None = UNSET) -> Any | HTTPValidationError | None:
        return await _get_schedule_timeline.asyncio(client=self._client, org_id=org_id, schedule_id=schedule_id, start=start, end=end)

    async def list_cover_requests(self, org_id: int, schedule_id: int) -> Any | HTTPValidationError | None:
        return await _list_cover_requests.asyncio(client=self._client, org_id=org_id, schedule_id=schedule_id)

    async def list_policies(self, org_id: int, *, team_id: int | Unset | None = UNSET) -> HTTPValidationError | list[EscalationPolicyResponse] | None:
        return await _list_policies.asyncio(client=self._client, org_id=org_id, team_id=team_id)

    async def list_schedules(self, org_id: int, *, team_id: int | Unset | None = UNSET) -> HTTPValidationError | list[OncallScheduleResponse] | None:
        return await _list_schedules.asyncio(client=self._client, org_id=org_id, team_id=team_id)

    async def mark_unavailable(self, org_id: int, schedule_id: int) -> Any | HTTPValidationError | None:
        return await _mark_unavailable.asyncio(client=self._client, org_id=org_id, schedule_id=schedule_id)

    async def update_layer(self, org_id: int, schedule_id: int, layer_id: int, *, body: LayerUpdate) -> Any | HTTPValidationError | None:
        return await _update_layer.asyncio(client=self._client, org_id=org_id, schedule_id=schedule_id, layer_id=layer_id, body=body)

    async def update_policy(self, org_id: int, policy_id: int, *, body: EscalationPolicyUpdate) -> EscalationPolicyResponse | HTTPValidationError | None:
        return await _update_policy.asyncio(client=self._client, org_id=org_id, policy_id=policy_id, body=body)

    async def update_schedule(self, org_id: int, schedule_id: int, *, body: ScheduleUpdate) -> HTTPValidationError | OncallScheduleResponse | None:
        return await _update_schedule.asyncio(client=self._client, org_id=org_id, schedule_id=schedule_id, body=body)
