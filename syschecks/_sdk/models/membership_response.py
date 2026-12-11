from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.org_role import OrgRole
from ..types import UNSET, Unset

T = TypeVar("T", bound="MembershipResponse")


@_attrs_define
class MembershipResponse:
    """
    Attributes:
        id (int):
        invited_at (str):
        is_pending (bool):
        organization_id (int):
        accepted_at (None | str | Unset):
        invited_by_id (int | None | Unset):
        role (OrgRole | Unset):
        user_id (int | None | Unset):
    """

    id: int
    invited_at: str
    is_pending: bool
    organization_id: int
    accepted_at: None | str | Unset = UNSET
    invited_by_id: int | None | Unset = UNSET
    role: OrgRole | Unset = UNSET
    user_id: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        invited_at = self.invited_at

        is_pending = self.is_pending

        organization_id = self.organization_id

        accepted_at: None | str | Unset
        if isinstance(self.accepted_at, Unset):
            accepted_at = UNSET
        else:
            accepted_at = self.accepted_at

        invited_by_id: int | None | Unset
        if isinstance(self.invited_by_id, Unset):
            invited_by_id = UNSET
        else:
            invited_by_id = self.invited_by_id

        role: str | Unset = UNSET
        if not isinstance(self.role, Unset):
            role = self.role.value

        user_id: int | None | Unset
        if isinstance(self.user_id, Unset):
            user_id = UNSET
        else:
            user_id = self.user_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "invited_at": invited_at,
                "is_pending": is_pending,
                "organization_id": organization_id,
            }
        )
        if accepted_at is not UNSET:
            field_dict["accepted_at"] = accepted_at
        if invited_by_id is not UNSET:
            field_dict["invited_by_id"] = invited_by_id
        if role is not UNSET:
            field_dict["role"] = role
        if user_id is not UNSET:
            field_dict["user_id"] = user_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        invited_at = d.pop("invited_at")

        is_pending = d.pop("is_pending")

        organization_id = d.pop("organization_id")

        def _parse_accepted_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        accepted_at = _parse_accepted_at(d.pop("accepted_at", UNSET))

        def _parse_invited_by_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        invited_by_id = _parse_invited_by_id(d.pop("invited_by_id", UNSET))

        _role = d.pop("role", UNSET)
        role: OrgRole | Unset
        if isinstance(_role, Unset):
            role = UNSET
        else:
            role = OrgRole(_role)

        def _parse_user_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        user_id = _parse_user_id(d.pop("user_id", UNSET))

        membership_response = cls(
            id=id,
            invited_at=invited_at,
            is_pending=is_pending,
            organization_id=organization_id,
            accepted_at=accepted_at,
            invited_by_id=invited_by_id,
            role=role,
            user_id=user_id,
        )

        membership_response.additional_properties = d
        return membership_response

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
