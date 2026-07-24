"""Auto-generated resource facade. Do not edit by hand."""
from __future__ import annotations

from datetime import datetime
from syschecks._sdk.models.audit_log_list_response import AuditLogListResponse
from syschecks._sdk.models.bulk_add_members_request import BulkAddMembersRequest
from syschecks._sdk.models.bulk_remove_members_request import BulkRemoveMembersRequest
from syschecks._sdk.models.http_validation_error import HTTPValidationError
from syschecks._sdk.models.import_organization_config_body import ImportOrganizationConfigBody
from syschecks._sdk.models.invitation_accept import InvitationAccept
from syschecks._sdk.models.member_invite import MemberInvite
from syschecks._sdk.models.membership_response import MembershipResponse
from syschecks._sdk.models.membership_update import MembershipUpdate
from syschecks._sdk.models.membership_with_user_response import MembershipWithUserResponse
from syschecks._sdk.models.organization_create import OrganizationCreate
from syschecks._sdk.models.organization_settings_limits_response import OrganizationSettingsLimitsResponse
from syschecks._sdk.models.organization_settings_response import OrganizationSettingsResponse
from syschecks._sdk.models.organization_settings_update import OrganizationSettingsUpdate
from syschecks._sdk.models.organization_update import OrganizationUpdate
from syschecks._sdk.models.organization_usage_response import OrganizationUsageResponse
from syschecks._sdk.models.organization_with_plan_response import OrganizationWithPlanResponse
from syschecks._sdk.models.personal_access_token_create import PersonalAccessTokenCreate
from syschecks._sdk.models.personal_access_token_created_response import PersonalAccessTokenCreatedResponse
from syschecks._sdk.models.personal_access_token_response import PersonalAccessTokenResponse
from syschecks._sdk.models.plan_response import PlanResponse
from syschecks._sdk.models.project_create import ProjectCreate
from syschecks._sdk.models.project_membership_create import ProjectMembershipCreate
from syschecks._sdk.models.project_membership_response import ProjectMembershipResponse
from syschecks._sdk.models.project_membership_update import ProjectMembershipUpdate
from syschecks._sdk.models.project_response import ProjectResponse
from syschecks._sdk.models.project_update import ProjectUpdate
from syschecks._sdk.types import UNSET
from syschecks._sdk.types import Unset
from typing import Any
from .._sdk.api.organizations import accept_invitation as _accept_invitation
from .._sdk.api.organizations import accept_invitation_by_token as _accept_invitation_by_token
from .._sdk.api.organizations import add_project_member as _add_project_member
from .._sdk.api.organizations import bulk_add_project_members as _bulk_add_project_members
from .._sdk.api.organizations import bulk_remove_project_members as _bulk_remove_project_members
from .._sdk.api.organizations import check_has_paid_public_plans as _check_has_paid_public_plans
from .._sdk.api.organizations import create_org_agent_registration_token as _create_org_agent_registration_token
from .._sdk.api.organizations import create_organization as _create_organization
from .._sdk.api.organizations import create_organization_project as _create_organization_project
from .._sdk.api.organizations import create_organization_token as _create_organization_token
from .._sdk.api.organizations import delete_org_agent as _delete_org_agent
from .._sdk.api.organizations import delete_organization as _delete_organization
from .._sdk.api.organizations import delete_organization_project as _delete_organization_project
from .._sdk.api.organizations import delete_organization_token as _delete_organization_token
from .._sdk.api.organizations import export_organization_audit_logs as _export_organization_audit_logs
from .._sdk.api.organizations import export_organization_config as _export_organization_config
from .._sdk.api.organizations import get_dependency_alerts as _get_dependency_alerts
from .._sdk.api.organizations import get_organization as _get_organization
from .._sdk.api.organizations import get_organization_audit_logs as _get_organization_audit_logs
from .._sdk.api.organizations import get_organization_audit_stats as _get_organization_audit_stats
from .._sdk.api.organizations import get_organization_by_slug as _get_organization_by_slug
from .._sdk.api.organizations import get_organization_plan as _get_organization_plan
from .._sdk.api.organizations import get_organization_project as _get_organization_project
from .._sdk.api.organizations import get_organization_settings as _get_organization_settings
from .._sdk.api.organizations import get_organization_settings_limits as _get_organization_settings_limits
from .._sdk.api.organizations import get_organization_usage as _get_organization_usage
from .._sdk.api.organizations import import_organization_config as _import_organization_config
from .._sdk.api.organizations import invite_member as _invite_member
from .._sdk.api.organizations import list_available_plans as _list_available_plans
from .._sdk.api.organizations import list_members as _list_members
from .._sdk.api.organizations import list_org_agents as _list_org_agents
from .._sdk.api.organizations import list_organization_projects as _list_organization_projects
from .._sdk.api.organizations import list_organization_tokens as _list_organization_tokens
from .._sdk.api.organizations import list_organizations as _list_organizations
from .._sdk.api.organizations import list_project_members as _list_project_members
from .._sdk.api.organizations import remove_member as _remove_member
from .._sdk.api.organizations import remove_project_member as _remove_project_member
from .._sdk.api.organizations import update_member_role as _update_member_role
from .._sdk.api.organizations import update_organization as _update_organization
from .._sdk.api.organizations import update_organization_project as _update_organization_project
from .._sdk.api.organizations import update_organization_settings as _update_organization_settings
from .._sdk.api.organizations import update_project_member as _update_project_member


class Organizations:
    def __init__(self, client) -> None:
        self._client = client

    def accept_invitation(self, org_id: int, *, body: InvitationAccept) -> Any | HTTPValidationError | None:
        return _accept_invitation.sync(client=self._client, org_id=org_id, body=body)

    def accept_invitation_by_token(self, *, token: str) -> Any | HTTPValidationError | None:
        return _accept_invitation_by_token.sync(client=self._client, token=token)

    def add_project_member(self, org_id: int, project_id: int, *, body: ProjectMembershipCreate) -> HTTPValidationError | ProjectMembershipResponse | None:
        return _add_project_member.sync(client=self._client, org_id=org_id, project_id=project_id, body=body)

    def bulk_add_project_members(self, org_id: int, project_id: int, *, body: BulkAddMembersRequest) -> HTTPValidationError | list[ProjectMembershipResponse] | None:
        return _bulk_add_project_members.sync(client=self._client, org_id=org_id, project_id=project_id, body=body)

    def bulk_remove_project_members(self, org_id: int, project_id: int, *, body: BulkRemoveMembersRequest) -> Any | HTTPValidationError | None:
        return _bulk_remove_project_members.sync(client=self._client, org_id=org_id, project_id=project_id, body=body)

    def check_has_paid_public_plans(self) -> syschecks._sdk.types.Response[typing.Any]:
        return _check_has_paid_public_plans.sync_detailed(client=self._client)

    def create_org_agent_registration_token(self, org_id: int) -> Any | HTTPValidationError | None:
        return _create_org_agent_registration_token.sync(client=self._client, org_id=org_id)

    def create_organization(self, *, body: OrganizationCreate) -> HTTPValidationError | OrganizationWithPlanResponse | None:
        return _create_organization.sync(client=self._client, body=body)

    def create_organization_project(self, org_id: int, *, body: ProjectCreate) -> HTTPValidationError | ProjectResponse | None:
        return _create_organization_project.sync(client=self._client, org_id=org_id, body=body)

    def create_organization_token(self, org_id: int, *, body: PersonalAccessTokenCreate) -> HTTPValidationError | PersonalAccessTokenCreatedResponse | None:
        return _create_organization_token.sync(client=self._client, org_id=org_id, body=body)

    def delete_org_agent(self, org_id: int, agent_id: int) -> Any | HTTPValidationError | None:
        return _delete_org_agent.sync(client=self._client, org_id=org_id, agent_id=agent_id)

    def delete_organization(self, org_id: int, *, confirm: str | Unset = UNSET) -> Any | HTTPValidationError | None:
        return _delete_organization.sync(client=self._client, org_id=org_id, confirm=confirm)

    def delete_organization_project(self, org_id: int, project_id: int) -> Any | HTTPValidationError | None:
        return _delete_organization_project.sync(client=self._client, org_id=org_id, project_id=project_id)

    def delete_organization_token(self, org_id: int, token_id: int) -> Any | HTTPValidationError | None:
        return _delete_organization_token.sync(client=self._client, org_id=org_id, token_id=token_id)

    def export_organization_audit_logs(self, org_id: int, *, from_date: datetime | Unset | None = UNSET, to_date: datetime | Unset | None = UNSET, format_: str | Unset = 'json') -> Any | HTTPValidationError | None:
        return _export_organization_audit_logs.sync(client=self._client, org_id=org_id, from_date=from_date, to_date=to_date, format_=format_)

    def export_organization_config(self, org_id: int) -> Any | HTTPValidationError | None:
        return _export_organization_config.sync(client=self._client, org_id=org_id)

    def get_dependency_alerts(self, org_id: int) -> Any | HTTPValidationError | None:
        return _get_dependency_alerts.sync(client=self._client, org_id=org_id)

    def get_organization(self, org_id: int) -> HTTPValidationError | OrganizationWithPlanResponse | None:
        return _get_organization.sync(client=self._client, org_id=org_id)

    def get_organization_audit_logs(self, org_id: int, *, page: int | Unset = 1, per_page: int | Unset = 50, action: str | Unset | None = UNSET, user_id: int | Unset | None = UNSET, resource_type: str | Unset | None = UNSET, from_date: datetime | Unset | None = UNSET, to_date: datetime | Unset | None = UNSET) -> AuditLogListResponse | HTTPValidationError | None:
        return _get_organization_audit_logs.sync(client=self._client, org_id=org_id, page=page, per_page=per_page, action=action, user_id=user_id, resource_type=resource_type, from_date=from_date, to_date=to_date)

    def get_organization_audit_stats(self, org_id: int, *, days: int | Unset = 30) -> Any | HTTPValidationError | None:
        return _get_organization_audit_stats.sync(client=self._client, org_id=org_id, days=days)

    def get_organization_by_slug(self, slug: str) -> HTTPValidationError | OrganizationWithPlanResponse | None:
        return _get_organization_by_slug.sync(client=self._client, slug=slug)

    def get_organization_plan(self, org_id: int) -> HTTPValidationError | PlanResponse | None:
        return _get_organization_plan.sync(client=self._client, org_id=org_id)

    def get_organization_project(self, org_id: int, project_id: int) -> HTTPValidationError | ProjectResponse | None:
        return _get_organization_project.sync(client=self._client, org_id=org_id, project_id=project_id)

    def get_organization_settings(self, org_id: int) -> HTTPValidationError | OrganizationSettingsResponse | None:
        return _get_organization_settings.sync(client=self._client, org_id=org_id)

    def get_organization_settings_limits(self, org_id: int) -> HTTPValidationError | OrganizationSettingsLimitsResponse | None:
        return _get_organization_settings_limits.sync(client=self._client, org_id=org_id)

    def get_organization_usage(self, org_id: int) -> HTTPValidationError | OrganizationUsageResponse | None:
        return _get_organization_usage.sync(client=self._client, org_id=org_id)

    def import_organization_config(self, org_id: int, *, body: ImportOrganizationConfigBody) -> Any | HTTPValidationError | None:
        return _import_organization_config.sync(client=self._client, org_id=org_id, body=body)

    def invite_member(self, org_id: int, *, body: MemberInvite) -> HTTPValidationError | MembershipResponse | None:
        return _invite_member.sync(client=self._client, org_id=org_id, body=body)

    def list_available_plans(self) -> list[PlanResponse] | None:
        return _list_available_plans.sync(client=self._client)

    def list_members(self, org_id: int, *, include_pending: bool | Unset = False) -> HTTPValidationError | list[MembershipWithUserResponse] | None:
        return _list_members.sync(client=self._client, org_id=org_id, include_pending=include_pending)

    def list_org_agents(self, org_id: int) -> Any | HTTPValidationError | None:
        return _list_org_agents.sync(client=self._client, org_id=org_id)

    def list_organization_projects(self, org_id: int, *, team_id: int | Unset = UNSET) -> HTTPValidationError | list[ProjectResponse] | None:
        return _list_organization_projects.sync(client=self._client, org_id=org_id, team_id=team_id)

    def list_organization_tokens(self, org_id: int) -> HTTPValidationError | list[PersonalAccessTokenResponse] | None:
        return _list_organization_tokens.sync(client=self._client, org_id=org_id)

    def list_organizations(self) -> list[OrganizationWithPlanResponse] | None:
        return _list_organizations.sync(client=self._client)

    def list_project_members(self, org_id: int, project_id: int) -> HTTPValidationError | list[ProjectMembershipResponse] | None:
        return _list_project_members.sync(client=self._client, org_id=org_id, project_id=project_id)

    def remove_member(self, org_id: int, user_id: int) -> Any | HTTPValidationError | None:
        return _remove_member.sync(client=self._client, org_id=org_id, user_id=user_id)

    def remove_project_member(self, org_id: int, project_id: int, user_id: int) -> Any | HTTPValidationError | None:
        return _remove_project_member.sync(client=self._client, org_id=org_id, project_id=project_id, user_id=user_id)

    def update_member_role(self, org_id: int, user_id: int, *, body: MembershipUpdate) -> HTTPValidationError | MembershipResponse | None:
        return _update_member_role.sync(client=self._client, org_id=org_id, user_id=user_id, body=body)

    def update_organization(self, org_id: int, *, body: OrganizationUpdate) -> HTTPValidationError | OrganizationWithPlanResponse | None:
        return _update_organization.sync(client=self._client, org_id=org_id, body=body)

    def update_organization_project(self, org_id: int, project_id: int, *, body: ProjectUpdate) -> HTTPValidationError | ProjectResponse | None:
        return _update_organization_project.sync(client=self._client, org_id=org_id, project_id=project_id, body=body)

    def update_organization_settings(self, org_id: int, *, body: OrganizationSettingsUpdate) -> HTTPValidationError | OrganizationSettingsResponse | None:
        return _update_organization_settings.sync(client=self._client, org_id=org_id, body=body)

    def update_project_member(self, org_id: int, project_id: int, user_id: int, *, body: ProjectMembershipUpdate) -> HTTPValidationError | ProjectMembershipResponse | None:
        return _update_project_member.sync(client=self._client, org_id=org_id, project_id=project_id, user_id=user_id, body=body)


class AsyncOrganizations:
    def __init__(self, client) -> None:
        self._client = client

    async def accept_invitation(self, org_id: int, *, body: InvitationAccept) -> Any | HTTPValidationError | None:
        return await _accept_invitation.asyncio(client=self._client, org_id=org_id, body=body)

    async def accept_invitation_by_token(self, *, token: str) -> Any | HTTPValidationError | None:
        return await _accept_invitation_by_token.asyncio(client=self._client, token=token)

    async def add_project_member(self, org_id: int, project_id: int, *, body: ProjectMembershipCreate) -> HTTPValidationError | ProjectMembershipResponse | None:
        return await _add_project_member.asyncio(client=self._client, org_id=org_id, project_id=project_id, body=body)

    async def bulk_add_project_members(self, org_id: int, project_id: int, *, body: BulkAddMembersRequest) -> HTTPValidationError | list[ProjectMembershipResponse] | None:
        return await _bulk_add_project_members.asyncio(client=self._client, org_id=org_id, project_id=project_id, body=body)

    async def bulk_remove_project_members(self, org_id: int, project_id: int, *, body: BulkRemoveMembersRequest) -> Any | HTTPValidationError | None:
        return await _bulk_remove_project_members.asyncio(client=self._client, org_id=org_id, project_id=project_id, body=body)

    async def check_has_paid_public_plans(self) -> syschecks._sdk.types.Response[typing.Any]:
        return await _check_has_paid_public_plans.asyncio_detailed(client=self._client)

    async def create_org_agent_registration_token(self, org_id: int) -> Any | HTTPValidationError | None:
        return await _create_org_agent_registration_token.asyncio(client=self._client, org_id=org_id)

    async def create_organization(self, *, body: OrganizationCreate) -> HTTPValidationError | OrganizationWithPlanResponse | None:
        return await _create_organization.asyncio(client=self._client, body=body)

    async def create_organization_project(self, org_id: int, *, body: ProjectCreate) -> HTTPValidationError | ProjectResponse | None:
        return await _create_organization_project.asyncio(client=self._client, org_id=org_id, body=body)

    async def create_organization_token(self, org_id: int, *, body: PersonalAccessTokenCreate) -> HTTPValidationError | PersonalAccessTokenCreatedResponse | None:
        return await _create_organization_token.asyncio(client=self._client, org_id=org_id, body=body)

    async def delete_org_agent(self, org_id: int, agent_id: int) -> Any | HTTPValidationError | None:
        return await _delete_org_agent.asyncio(client=self._client, org_id=org_id, agent_id=agent_id)

    async def delete_organization(self, org_id: int, *, confirm: str | Unset = UNSET) -> Any | HTTPValidationError | None:
        return await _delete_organization.asyncio(client=self._client, org_id=org_id, confirm=confirm)

    async def delete_organization_project(self, org_id: int, project_id: int) -> Any | HTTPValidationError | None:
        return await _delete_organization_project.asyncio(client=self._client, org_id=org_id, project_id=project_id)

    async def delete_organization_token(self, org_id: int, token_id: int) -> Any | HTTPValidationError | None:
        return await _delete_organization_token.asyncio(client=self._client, org_id=org_id, token_id=token_id)

    async def export_organization_audit_logs(self, org_id: int, *, from_date: datetime | Unset | None = UNSET, to_date: datetime | Unset | None = UNSET, format_: str | Unset = 'json') -> Any | HTTPValidationError | None:
        return await _export_organization_audit_logs.asyncio(client=self._client, org_id=org_id, from_date=from_date, to_date=to_date, format_=format_)

    async def export_organization_config(self, org_id: int) -> Any | HTTPValidationError | None:
        return await _export_organization_config.asyncio(client=self._client, org_id=org_id)

    async def get_dependency_alerts(self, org_id: int) -> Any | HTTPValidationError | None:
        return await _get_dependency_alerts.asyncio(client=self._client, org_id=org_id)

    async def get_organization(self, org_id: int) -> HTTPValidationError | OrganizationWithPlanResponse | None:
        return await _get_organization.asyncio(client=self._client, org_id=org_id)

    async def get_organization_audit_logs(self, org_id: int, *, page: int | Unset = 1, per_page: int | Unset = 50, action: str | Unset | None = UNSET, user_id: int | Unset | None = UNSET, resource_type: str | Unset | None = UNSET, from_date: datetime | Unset | None = UNSET, to_date: datetime | Unset | None = UNSET) -> AuditLogListResponse | HTTPValidationError | None:
        return await _get_organization_audit_logs.asyncio(client=self._client, org_id=org_id, page=page, per_page=per_page, action=action, user_id=user_id, resource_type=resource_type, from_date=from_date, to_date=to_date)

    async def get_organization_audit_stats(self, org_id: int, *, days: int | Unset = 30) -> Any | HTTPValidationError | None:
        return await _get_organization_audit_stats.asyncio(client=self._client, org_id=org_id, days=days)

    async def get_organization_by_slug(self, slug: str) -> HTTPValidationError | OrganizationWithPlanResponse | None:
        return await _get_organization_by_slug.asyncio(client=self._client, slug=slug)

    async def get_organization_plan(self, org_id: int) -> HTTPValidationError | PlanResponse | None:
        return await _get_organization_plan.asyncio(client=self._client, org_id=org_id)

    async def get_organization_project(self, org_id: int, project_id: int) -> HTTPValidationError | ProjectResponse | None:
        return await _get_organization_project.asyncio(client=self._client, org_id=org_id, project_id=project_id)

    async def get_organization_settings(self, org_id: int) -> HTTPValidationError | OrganizationSettingsResponse | None:
        return await _get_organization_settings.asyncio(client=self._client, org_id=org_id)

    async def get_organization_settings_limits(self, org_id: int) -> HTTPValidationError | OrganizationSettingsLimitsResponse | None:
        return await _get_organization_settings_limits.asyncio(client=self._client, org_id=org_id)

    async def get_organization_usage(self, org_id: int) -> HTTPValidationError | OrganizationUsageResponse | None:
        return await _get_organization_usage.asyncio(client=self._client, org_id=org_id)

    async def import_organization_config(self, org_id: int, *, body: ImportOrganizationConfigBody) -> Any | HTTPValidationError | None:
        return await _import_organization_config.asyncio(client=self._client, org_id=org_id, body=body)

    async def invite_member(self, org_id: int, *, body: MemberInvite) -> HTTPValidationError | MembershipResponse | None:
        return await _invite_member.asyncio(client=self._client, org_id=org_id, body=body)

    async def list_available_plans(self) -> list[PlanResponse] | None:
        return await _list_available_plans.asyncio(client=self._client)

    async def list_members(self, org_id: int, *, include_pending: bool | Unset = False) -> HTTPValidationError | list[MembershipWithUserResponse] | None:
        return await _list_members.asyncio(client=self._client, org_id=org_id, include_pending=include_pending)

    async def list_org_agents(self, org_id: int) -> Any | HTTPValidationError | None:
        return await _list_org_agents.asyncio(client=self._client, org_id=org_id)

    async def list_organization_projects(self, org_id: int, *, team_id: int | Unset = UNSET) -> HTTPValidationError | list[ProjectResponse] | None:
        return await _list_organization_projects.asyncio(client=self._client, org_id=org_id, team_id=team_id)

    async def list_organization_tokens(self, org_id: int) -> HTTPValidationError | list[PersonalAccessTokenResponse] | None:
        return await _list_organization_tokens.asyncio(client=self._client, org_id=org_id)

    async def list_organizations(self) -> list[OrganizationWithPlanResponse] | None:
        return await _list_organizations.asyncio(client=self._client)

    async def list_project_members(self, org_id: int, project_id: int) -> HTTPValidationError | list[ProjectMembershipResponse] | None:
        return await _list_project_members.asyncio(client=self._client, org_id=org_id, project_id=project_id)

    async def remove_member(self, org_id: int, user_id: int) -> Any | HTTPValidationError | None:
        return await _remove_member.asyncio(client=self._client, org_id=org_id, user_id=user_id)

    async def remove_project_member(self, org_id: int, project_id: int, user_id: int) -> Any | HTTPValidationError | None:
        return await _remove_project_member.asyncio(client=self._client, org_id=org_id, project_id=project_id, user_id=user_id)

    async def update_member_role(self, org_id: int, user_id: int, *, body: MembershipUpdate) -> HTTPValidationError | MembershipResponse | None:
        return await _update_member_role.asyncio(client=self._client, org_id=org_id, user_id=user_id, body=body)

    async def update_organization(self, org_id: int, *, body: OrganizationUpdate) -> HTTPValidationError | OrganizationWithPlanResponse | None:
        return await _update_organization.asyncio(client=self._client, org_id=org_id, body=body)

    async def update_organization_project(self, org_id: int, project_id: int, *, body: ProjectUpdate) -> HTTPValidationError | ProjectResponse | None:
        return await _update_organization_project.asyncio(client=self._client, org_id=org_id, project_id=project_id, body=body)

    async def update_organization_settings(self, org_id: int, *, body: OrganizationSettingsUpdate) -> HTTPValidationError | OrganizationSettingsResponse | None:
        return await _update_organization_settings.asyncio(client=self._client, org_id=org_id, body=body)

    async def update_project_member(self, org_id: int, project_id: int, user_id: int, *, body: ProjectMembershipUpdate) -> HTTPValidationError | ProjectMembershipResponse | None:
        return await _update_project_member.asyncio(client=self._client, org_id=org_id, project_id=project_id, user_id=user_id, body=body)
