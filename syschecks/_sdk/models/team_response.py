from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="TeamResponse")


@_attrs_define
class TeamResponse:
    """
    Attributes:
        created_by_id (int):
        id (int):
        is_active (bool):
        member_count (int):
        name (str):
        organization_id (int):
        slug (str):
        created_at (None | str | Unset):
        description (None | str | Unset):
        updated_at (None | str | Unset):
    """

    created_by_id: int
    id: int
    is_active: bool
    member_count: int
    name: str
    organization_id: int
    slug: str
    created_at: None | str | Unset = UNSET
    description: None | str | Unset = UNSET
    updated_at: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        created_by_id = self.created_by_id

        id = self.id

        is_active = self.is_active

        member_count = self.member_count

        name = self.name

        organization_id = self.organization_id

        slug = self.slug

        created_at: None | str | Unset
        if isinstance(self.created_at, Unset):
            created_at = UNSET
        else:
            created_at = self.created_at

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
                "created_by_id": created_by_id,
                "id": id,
                "is_active": is_active,
                "member_count": member_count,
                "name": name,
                "organization_id": organization_id,
                "slug": slug,
            }
        )
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if description is not UNSET:
            field_dict["description"] = description
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        created_by_id = d.pop("created_by_id")

        id = d.pop("id")

        is_active = d.pop("is_active")

        member_count = d.pop("member_count")

        name = d.pop("name")

        organization_id = d.pop("organization_id")

        slug = d.pop("slug")

        def _parse_created_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        created_at = _parse_created_at(d.pop("created_at", UNSET))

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

        team_response = cls(
            created_by_id=created_by_id,
            id=id,
            is_active=is_active,
            member_count=member_count,
            name=name,
            organization_id=organization_id,
            slug=slug,
            created_at=created_at,
            description=description,
            updated_at=updated_at,
        )

        team_response.additional_properties = d
        return team_response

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
