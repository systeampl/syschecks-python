from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.org_role import OrgRole
from ..types import UNSET, Unset

T = TypeVar("T", bound="AdminMembershipCreate")


@_attrs_define
class AdminMembershipCreate:
    """Admin-only direct membership assignment (bypasses invitation flow).

    Attributes:
        user_id (int):
        role (OrgRole | Unset):
    """

    user_id: int
    role: OrgRole | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        user_id = self.user_id

        role: str | Unset = UNSET
        if not isinstance(self.role, Unset):
            role = self.role.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "user_id": user_id,
            }
        )
        if role is not UNSET:
            field_dict["role"] = role

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        user_id = d.pop("user_id")

        _role = d.pop("role", UNSET)
        role: OrgRole | Unset
        if isinstance(_role, Unset):
            role = UNSET
        else:
            role = OrgRole(_role)

        admin_membership_create = cls(
            user_id=user_id,
            role=role,
        )

        admin_membership_create.additional_properties = d
        return admin_membership_create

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
