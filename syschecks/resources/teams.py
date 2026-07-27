"""Auto-generated resource facade. Do not edit by hand."""
from __future__ import annotations

from syschecks._sdk.models.http_validation_error import HTTPValidationError
from syschecks._sdk.models.member_add import MemberAdd
from syschecks._sdk.models.member_role_update import MemberRoleUpdate
from syschecks._sdk.models.resource_assign import ResourceAssign
from syschecks._sdk.models.team_create import TeamCreate
from syschecks._sdk.models.team_detail_response import TeamDetailResponse
from syschecks._sdk.models.team_member_response import TeamMemberResponse
from syschecks._sdk.models.team_response import TeamResponse
from syschecks._sdk.models.team_update import TeamUpdate
from syschecks._sdk.models.team_with_counts_response import TeamWithCountsResponse
from typing import Any
from .._sdk.api.teams import add_team_member as _add_team_member
from .._sdk.api.teams import assign_team_resources as _assign_team_resources
from .._sdk.api.teams import create_team as _create_team
from .._sdk.api.teams import delete_team as _delete_team
from .._sdk.api.teams import get_team as _get_team
from .._sdk.api.teams import get_team_resources as _get_team_resources
from .._sdk.api.teams import list_teams as _list_teams
from .._sdk.api.teams import remove_team_member as _remove_team_member
from .._sdk.api.teams import update_team as _update_team
from .._sdk.api.teams import update_team_member_role as _update_team_member_role


class Teams:
    def __init__(self, client) -> None:
        self._client = client

    def add_team_member(self, org_id: int, team_id: int, *, body: MemberAdd) -> HTTPValidationError | TeamMemberResponse | None:
        return _add_team_member.sync(client=self._client, org_id=org_id, team_id=team_id, body=body)

    def assign_team_resources(self, org_id: int, team_id: int, *, body: ResourceAssign) -> Any | HTTPValidationError | None:
        return _assign_team_resources.sync(client=self._client, org_id=org_id, team_id=team_id, body=body)

    def create_team(self, org_id: int, *, body: TeamCreate) -> HTTPValidationError | TeamResponse | None:
        return _create_team.sync(client=self._client, org_id=org_id, body=body)

    def delete_team(self, org_id: int, team_id: int) -> Any | HTTPValidationError | None:
        return _delete_team.sync(client=self._client, org_id=org_id, team_id=team_id)

    def get_team(self, org_id: int, team_id: int) -> HTTPValidationError | TeamDetailResponse | None:
        return _get_team.sync(client=self._client, org_id=org_id, team_id=team_id)

    def get_team_resources(self, org_id: int, team_id: int) -> Any | HTTPValidationError | None:
        return _get_team_resources.sync(client=self._client, org_id=org_id, team_id=team_id)

    def list_teams(self, org_id: int) -> HTTPValidationError | list[TeamWithCountsResponse] | None:
        return _list_teams.sync(client=self._client, org_id=org_id)

    def remove_team_member(self, org_id: int, team_id: int, user_id: int) -> Any | HTTPValidationError | None:
        return _remove_team_member.sync(client=self._client, org_id=org_id, team_id=team_id, user_id=user_id)

    def update_team(self, org_id: int, team_id: int, *, body: TeamUpdate) -> HTTPValidationError | TeamResponse | None:
        return _update_team.sync(client=self._client, org_id=org_id, team_id=team_id, body=body)

    def update_team_member_role(self, org_id: int, team_id: int, user_id: int, *, body: MemberRoleUpdate) -> HTTPValidationError | TeamMemberResponse | None:
        return _update_team_member_role.sync(client=self._client, org_id=org_id, team_id=team_id, user_id=user_id, body=body)


class AsyncTeams:
    def __init__(self, client) -> None:
        self._client = client

    async def add_team_member(self, org_id: int, team_id: int, *, body: MemberAdd) -> HTTPValidationError | TeamMemberResponse | None:
        return await _add_team_member.asyncio(client=self._client, org_id=org_id, team_id=team_id, body=body)

    async def assign_team_resources(self, org_id: int, team_id: int, *, body: ResourceAssign) -> Any | HTTPValidationError | None:
        return await _assign_team_resources.asyncio(client=self._client, org_id=org_id, team_id=team_id, body=body)

    async def create_team(self, org_id: int, *, body: TeamCreate) -> HTTPValidationError | TeamResponse | None:
        return await _create_team.asyncio(client=self._client, org_id=org_id, body=body)

    async def delete_team(self, org_id: int, team_id: int) -> Any | HTTPValidationError | None:
        return await _delete_team.asyncio(client=self._client, org_id=org_id, team_id=team_id)

    async def get_team(self, org_id: int, team_id: int) -> HTTPValidationError | TeamDetailResponse | None:
        return await _get_team.asyncio(client=self._client, org_id=org_id, team_id=team_id)

    async def get_team_resources(self, org_id: int, team_id: int) -> Any | HTTPValidationError | None:
        return await _get_team_resources.asyncio(client=self._client, org_id=org_id, team_id=team_id)

    async def list_teams(self, org_id: int) -> HTTPValidationError | list[TeamWithCountsResponse] | None:
        return await _list_teams.asyncio(client=self._client, org_id=org_id)

    async def remove_team_member(self, org_id: int, team_id: int, user_id: int) -> Any | HTTPValidationError | None:
        return await _remove_team_member.asyncio(client=self._client, org_id=org_id, team_id=team_id, user_id=user_id)

    async def update_team(self, org_id: int, team_id: int, *, body: TeamUpdate) -> HTTPValidationError | TeamResponse | None:
        return await _update_team.asyncio(client=self._client, org_id=org_id, team_id=team_id, body=body)

    async def update_team_member_role(self, org_id: int, team_id: int, user_id: int, *, body: MemberRoleUpdate) -> HTTPValidationError | TeamMemberResponse | None:
        return await _update_team_member_role.asyncio(client=self._client, org_id=org_id, team_id=team_id, user_id=user_id, body=body)
