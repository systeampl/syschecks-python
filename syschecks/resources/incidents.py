"""Auto-generated resource facade. Do not edit by hand."""
from __future__ import annotations

from syschecks._sdk.models.body_acknowledge_incident_api_checks_check_id_incidents_log_id_ack_post import BodyAcknowledgeIncidentApiChecksCheckIdIncidentsLogIdAckPost
from syschecks._sdk.models.http_validation_error import HTTPValidationError
from syschecks._sdk.models.note_create import NoteCreate
from syschecks._sdk.models.role_assign_request import RoleAssignRequest
from syschecks._sdk.types import UNSET
from syschecks._sdk.types import Unset
from typing import Any
from .._sdk.api.incidents import acknowledge_incident as _acknowledge_incident
from .._sdk.api.incidents import acknowledge_incident_by_token as _acknowledge_incident_by_token
from .._sdk.api.incidents import acknowledge_incident_page as _acknowledge_incident_page
from .._sdk.api.incidents import add_incident_note as _add_incident_note
from .._sdk.api.incidents import assign_incident_role as _assign_incident_role
from .._sdk.api.incidents import get_incident_acknowledgments as _get_incident_acknowledgments
from .._sdk.api.incidents import get_incident_notification_deliveries as _get_incident_notification_deliveries
from .._sdk.api.incidents import get_incident_timeline as _get_incident_timeline
from .._sdk.api.incidents import list_incident_notes as _list_incident_notes
from .._sdk.api.incidents import list_incident_roles as _list_incident_roles
from .._sdk.api.incidents import list_incidents as _list_incidents
from .._sdk.api.incidents import star_timeline_event as _star_timeline_event
from .._sdk.api.incidents import unassign_incident_role as _unassign_incident_role
from .._sdk.api.incidents import unstar_timeline_event as _unstar_timeline_event


class Incidents:
    def __init__(self, client) -> None:
        self._client = client

    def acknowledge_incident(self, check_id: int, log_id: int, *, body: BodyAcknowledgeIncidentApiChecksCheckIdIncidentsLogIdAckPost | Unset = UNSET) -> Any | HTTPValidationError | None:
        return _acknowledge_incident.sync(client=self._client, check_id=check_id, log_id=log_id, body=body)

    def acknowledge_incident_by_token(self, token: str) -> HTTPValidationError | str | None:
        return _acknowledge_incident_by_token.sync(client=self._client, token=token)

    def acknowledge_incident_page(self, token: str) -> HTTPValidationError | str | None:
        return _acknowledge_incident_page.sync(client=self._client, token=token)

    def add_incident_note(self, org_id: int, incident_type: str, ref_id: int, *, body: NoteCreate) -> Any | HTTPValidationError | None:
        return _add_incident_note.sync(client=self._client, org_id=org_id, incident_type=incident_type, ref_id=ref_id, body=body)

    def assign_incident_role(self, org_id: int, incident_type: str, ref_id: int, *, body: RoleAssignRequest) -> Any | HTTPValidationError | None:
        return _assign_incident_role.sync(client=self._client, org_id=org_id, incident_type=incident_type, ref_id=ref_id, body=body)

    def get_incident_acknowledgments(self, check_id: int, log_id: int) -> Any | HTTPValidationError | None:
        return _get_incident_acknowledgments.sync(client=self._client, check_id=check_id, log_id=log_id)

    def get_incident_notification_deliveries(self, org_id: int, incident_type: str, ref_id: int) -> Any | HTTPValidationError | None:
        return _get_incident_notification_deliveries.sync(client=self._client, org_id=org_id, incident_type=incident_type, ref_id=ref_id)

    def get_incident_timeline(self, org_id: int, incident_type: str, ref_id: int) -> Any | HTTPValidationError | None:
        return _get_incident_timeline.sync(client=self._client, org_id=org_id, incident_type=incident_type, ref_id=ref_id)

    def list_incident_notes(self, org_id: int, incident_type: str, ref_id: int) -> Any | HTTPValidationError | None:
        return _list_incident_notes.sync(client=self._client, org_id=org_id, incident_type=incident_type, ref_id=ref_id)

    def list_incident_roles(self, org_id: int, incident_type: str, ref_id: int) -> Any | HTTPValidationError | None:
        return _list_incident_roles.sync(client=self._client, org_id=org_id, incident_type=incident_type, ref_id=ref_id)

    def list_incidents(self, *, period: str | Unset = '30d', status: str | Unset | None = UNSET, acknowledged: str | Unset | None = UNSET, search: str | Unset | None = UNSET, sort_key: str | Unset | None = UNSET, sort_dir: str | Unset | None = 'desc', limit: int | Unset = 50, offset: int | Unset = 0, organization_id: int | Unset | None = UNSET) -> Any | HTTPValidationError | None:
        return _list_incidents.sync(client=self._client, period=period, status=status, acknowledged=acknowledged, search=search, sort_key=sort_key, sort_dir=sort_dir, limit=limit, offset=offset, organization_id=organization_id)

    def star_timeline_event(self, org_id: int, incident_type: str, ref_id: int, activity_id: int) -> Any | HTTPValidationError | None:
        return _star_timeline_event.sync(client=self._client, org_id=org_id, incident_type=incident_type, ref_id=ref_id, activity_id=activity_id)

    def unassign_incident_role(self, org_id: int, incident_type: str, ref_id: int, assignment_id: int) -> Any | HTTPValidationError | None:
        return _unassign_incident_role.sync(client=self._client, org_id=org_id, incident_type=incident_type, ref_id=ref_id, assignment_id=assignment_id)

    def unstar_timeline_event(self, org_id: int, incident_type: str, ref_id: int, activity_id: int) -> Any | HTTPValidationError | None:
        return _unstar_timeline_event.sync(client=self._client, org_id=org_id, incident_type=incident_type, ref_id=ref_id, activity_id=activity_id)


class AsyncIncidents:
    def __init__(self, client) -> None:
        self._client = client

    async def acknowledge_incident(self, check_id: int, log_id: int, *, body: BodyAcknowledgeIncidentApiChecksCheckIdIncidentsLogIdAckPost | Unset = UNSET) -> Any | HTTPValidationError | None:
        return await _acknowledge_incident.asyncio(client=self._client, check_id=check_id, log_id=log_id, body=body)

    async def acknowledge_incident_by_token(self, token: str) -> HTTPValidationError | str | None:
        return await _acknowledge_incident_by_token.asyncio(client=self._client, token=token)

    async def acknowledge_incident_page(self, token: str) -> HTTPValidationError | str | None:
        return await _acknowledge_incident_page.asyncio(client=self._client, token=token)

    async def add_incident_note(self, org_id: int, incident_type: str, ref_id: int, *, body: NoteCreate) -> Any | HTTPValidationError | None:
        return await _add_incident_note.asyncio(client=self._client, org_id=org_id, incident_type=incident_type, ref_id=ref_id, body=body)

    async def assign_incident_role(self, org_id: int, incident_type: str, ref_id: int, *, body: RoleAssignRequest) -> Any | HTTPValidationError | None:
        return await _assign_incident_role.asyncio(client=self._client, org_id=org_id, incident_type=incident_type, ref_id=ref_id, body=body)

    async def get_incident_acknowledgments(self, check_id: int, log_id: int) -> Any | HTTPValidationError | None:
        return await _get_incident_acknowledgments.asyncio(client=self._client, check_id=check_id, log_id=log_id)

    async def get_incident_notification_deliveries(self, org_id: int, incident_type: str, ref_id: int) -> Any | HTTPValidationError | None:
        return await _get_incident_notification_deliveries.asyncio(client=self._client, org_id=org_id, incident_type=incident_type, ref_id=ref_id)

    async def get_incident_timeline(self, org_id: int, incident_type: str, ref_id: int) -> Any | HTTPValidationError | None:
        return await _get_incident_timeline.asyncio(client=self._client, org_id=org_id, incident_type=incident_type, ref_id=ref_id)

    async def list_incident_notes(self, org_id: int, incident_type: str, ref_id: int) -> Any | HTTPValidationError | None:
        return await _list_incident_notes.asyncio(client=self._client, org_id=org_id, incident_type=incident_type, ref_id=ref_id)

    async def list_incident_roles(self, org_id: int, incident_type: str, ref_id: int) -> Any | HTTPValidationError | None:
        return await _list_incident_roles.asyncio(client=self._client, org_id=org_id, incident_type=incident_type, ref_id=ref_id)

    async def list_incidents(self, *, period: str | Unset = '30d', status: str | Unset | None = UNSET, acknowledged: str | Unset | None = UNSET, search: str | Unset | None = UNSET, sort_key: str | Unset | None = UNSET, sort_dir: str | Unset | None = 'desc', limit: int | Unset = 50, offset: int | Unset = 0, organization_id: int | Unset | None = UNSET) -> Any | HTTPValidationError | None:
        return await _list_incidents.asyncio(client=self._client, period=period, status=status, acknowledged=acknowledged, search=search, sort_key=sort_key, sort_dir=sort_dir, limit=limit, offset=offset, organization_id=organization_id)

    async def star_timeline_event(self, org_id: int, incident_type: str, ref_id: int, activity_id: int) -> Any | HTTPValidationError | None:
        return await _star_timeline_event.asyncio(client=self._client, org_id=org_id, incident_type=incident_type, ref_id=ref_id, activity_id=activity_id)

    async def unassign_incident_role(self, org_id: int, incident_type: str, ref_id: int, assignment_id: int) -> Any | HTTPValidationError | None:
        return await _unassign_incident_role.asyncio(client=self._client, org_id=org_id, incident_type=incident_type, ref_id=ref_id, assignment_id=assignment_id)

    async def unstar_timeline_event(self, org_id: int, incident_type: str, ref_id: int, activity_id: int) -> Any | HTTPValidationError | None:
        return await _unstar_timeline_event.asyncio(client=self._client, org_id=org_id, incident_type=incident_type, ref_id=ref_id, activity_id=activity_id)
