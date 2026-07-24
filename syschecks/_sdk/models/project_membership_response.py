from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse
from typing_extensions import Self

from ..models.project_role import ProjectRole
from ..types import UNSET, Unset

T = TypeVar("T", bound="ProjectMembershipResponse")


@_attrs_define
class ProjectMembershipResponse:
    """
    Attributes:
        id (int):
        user_id (int):
        project_id (int):
        role (ProjectRole):
        added_at (datetime.datetime):
        user_email (None | str | Unset):
        user_full_name (None | str | Unset):
        added_by_id (int | None | Unset):
        added_by_email (None | str | Unset):
    """

    id: int
    user_id: int
    project_id: int
    role: ProjectRole
    added_at: datetime.datetime
    user_email: None | str | Unset = UNSET
    user_full_name: None | str | Unset = UNSET
    added_by_id: int | None | Unset = UNSET
    added_by_email: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        user_id = self.user_id

        project_id = self.project_id

        role = self.role.value

        added_at = self.added_at.isoformat()

        user_email: None | str | Unset
        if isinstance(self.user_email, Unset):
            user_email = UNSET
        else:
            user_email = self.user_email

        user_full_name: None | str | Unset
        if isinstance(self.user_full_name, Unset):
            user_full_name = UNSET
        else:
            user_full_name = self.user_full_name

        added_by_id: int | None | Unset
        if isinstance(self.added_by_id, Unset):
            added_by_id = UNSET
        else:
            added_by_id = self.added_by_id

        added_by_email: None | str | Unset
        if isinstance(self.added_by_email, Unset):
            added_by_email = UNSET
        else:
            added_by_email = self.added_by_email

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "user_id": user_id,
                "project_id": project_id,
                "role": role,
                "added_at": added_at,
            }
        )
        if user_email is not UNSET:
            field_dict["user_email"] = user_email
        if user_full_name is not UNSET:
            field_dict["user_full_name"] = user_full_name
        if added_by_id is not UNSET:
            field_dict["added_by_id"] = added_by_id
        if added_by_email is not UNSET:
            field_dict["added_by_email"] = added_by_email

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        user_id = d.pop("user_id")

        project_id = d.pop("project_id")

        role = ProjectRole(d.pop("role"))

        added_at = isoparse(d.pop("added_at"))

        def _parse_user_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        user_email = _parse_user_email(d.pop("user_email", UNSET))

        def _parse_user_full_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        user_full_name = _parse_user_full_name(d.pop("user_full_name", UNSET))

        def _parse_added_by_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        added_by_id = _parse_added_by_id(d.pop("added_by_id", UNSET))

        def _parse_added_by_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        added_by_email = _parse_added_by_email(d.pop("added_by_email", UNSET))

        project_membership_response = cls(
            id=id,
            user_id=user_id,
            project_id=project_id,
            role=role,
            added_at=added_at,
            user_email=user_email,
            user_full_name=user_full_name,
            added_by_id=added_by_id,
            added_by_email=added_by_email,
        )

        project_membership_response.additional_properties = d
        return project_membership_response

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
