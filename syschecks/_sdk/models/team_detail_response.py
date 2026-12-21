from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.team_member_response import TeamMemberResponse


T = TypeVar("T", bound="TeamDetailResponse")


@_attrs_define
class TeamDetailResponse:
    """
    Attributes:
        id (int):
        integration_key_count (int):
        is_active (bool):
        member_count (int):
        members (list[TeamMemberResponse]):
        name (str):
        organization_id (int):
        policy_count (int):
        project_count (int):
        schedule_count (int):
        slug (str):
        created_at (None | str | Unset):
        created_by_id (int | None | Unset):
        description (None | str | Unset):
        updated_at (None | str | Unset):
    """

    id: int
    integration_key_count: int
    is_active: bool
    member_count: int
    members: list[TeamMemberResponse]
    name: str
    organization_id: int
    policy_count: int
    project_count: int
    schedule_count: int
    slug: str
    created_at: None | str | Unset = UNSET
    created_by_id: int | None | Unset = UNSET
    description: None | str | Unset = UNSET
    updated_at: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        integration_key_count = self.integration_key_count

        is_active = self.is_active

        member_count = self.member_count

        members = []
        for members_item_data in self.members:
            members_item = members_item_data.to_dict()
            members.append(members_item)

        name = self.name

        organization_id = self.organization_id

        policy_count = self.policy_count

        project_count = self.project_count

        schedule_count = self.schedule_count

        slug = self.slug

        created_at: None | str | Unset
        if isinstance(self.created_at, Unset):
            created_at = UNSET
        else:
            created_at = self.created_at

        created_by_id: int | None | Unset
        if isinstance(self.created_by_id, Unset):
            created_by_id = UNSET
        else:
            created_by_id = self.created_by_id

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        updated_at: None | str | Unset
        if isinstance(self.updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = self.updated_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "integration_key_count": integration_key_count,
                "is_active": is_active,
                "member_count": member_count,
                "members": members,
                "name": name,
                "organization_id": organization_id,
                "policy_count": policy_count,
                "project_count": project_count,
                "schedule_count": schedule_count,
                "slug": slug,
            }
        )
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if created_by_id is not UNSET:
            field_dict["created_by_id"] = created_by_id
        if description is not UNSET:
            field_dict["description"] = description
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.team_member_response import TeamMemberResponse

        d = dict(src_dict)
        id = d.pop("id")

        integration_key_count = d.pop("integration_key_count")

        is_active = d.pop("is_active")

        member_count = d.pop("member_count")

        members = []
        _members = d.pop("members")
        for members_item_data in _members:
            members_item = TeamMemberResponse.from_dict(members_item_data)

            members.append(members_item)

        name = d.pop("name")

        organization_id = d.pop("organization_id")

        policy_count = d.pop("policy_count")

        project_count = d.pop("project_count")

        schedule_count = d.pop("schedule_count")

        slug = d.pop("slug")

        def _parse_created_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        created_at = _parse_created_at(d.pop("created_at", UNSET))

        def _parse_created_by_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        created_by_id = _parse_created_by_id(d.pop("created_by_id", UNSET))

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_updated_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        updated_at = _parse_updated_at(d.pop("updated_at", UNSET))

        team_detail_response = cls(
            id=id,
            integration_key_count=integration_key_count,
            is_active=is_active,
            member_count=member_count,
            members=members,
            name=name,
            organization_id=organization_id,
            policy_count=policy_count,
            project_count=project_count,
            schedule_count=schedule_count,
            slug=slug,
            created_at=created_at,
            created_by_id=created_by_id,
            description=description,
            updated_at=updated_at,
        )

        team_detail_response.additional_properties = d
        return team_detail_response

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
