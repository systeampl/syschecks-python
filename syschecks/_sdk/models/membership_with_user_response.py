from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.org_role import OrgRole
from ..types import UNSET, Unset

T = TypeVar("T", bound="MembershipWithUserResponse")


@_attrs_define
class MembershipWithUserResponse:
    """
    Attributes:
        id (int):
        organization_id (int):
        invited_at (datetime.datetime):
        is_pending (bool):
        user_email (str):
        role (OrgRole | Unset):
        user_id (int | None | Unset):
        invited_by_id (int | None | Unset):
        accepted_at (datetime.datetime | None | Unset):
        user_full_name (None | str | Unset):
    """

    id: int
    organization_id: int
    invited_at: datetime.datetime
    is_pending: bool
    user_email: str
    role: OrgRole | Unset = UNSET
    user_id: int | None | Unset = UNSET
    invited_by_id: int | None | Unset = UNSET
    accepted_at: datetime.datetime | None | Unset = UNSET
    user_full_name: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        organization_id = self.organization_id

        invited_at = self.invited_at.isoformat()

        is_pending = self.is_pending

        user_email = self.user_email

        role: str | Unset = UNSET
        if not isinstance(self.role, Unset):
            role = self.role.value

        user_id: int | None | Unset
        if isinstance(self.user_id, Unset):
            user_id = UNSET
        else:
            user_id = self.user_id

        invited_by_id: int | None | Unset
        if isinstance(self.invited_by_id, Unset):
            invited_by_id = UNSET
        else:
            invited_by_id = self.invited_by_id

        accepted_at: None | str | Unset
        if isinstance(self.accepted_at, Unset):
            accepted_at = UNSET
        elif isinstance(self.accepted_at, datetime.datetime):
            accepted_at = self.accepted_at.isoformat()
        else:
            accepted_at = self.accepted_at

        user_full_name: None | str | Unset
        if isinstance(self.user_full_name, Unset):
            user_full_name = UNSET
        else:
            user_full_name = self.user_full_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "organization_id": organization_id,
                "invited_at": invited_at,
                "is_pending": is_pending,
                "user_email": user_email,
            }
        )
        if role is not UNSET:
            field_dict["role"] = role
        if user_id is not UNSET:
            field_dict["user_id"] = user_id
        if invited_by_id is not UNSET:
            field_dict["invited_by_id"] = invited_by_id
        if accepted_at is not UNSET:
            field_dict["accepted_at"] = accepted_at
        if user_full_name is not UNSET:
            field_dict["user_full_name"] = user_full_name

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        organization_id = d.pop("organization_id")

        invited_at = datetime.datetime.fromisoformat(d.pop("invited_at"))

        is_pending = d.pop("is_pending")

        user_email = d.pop("user_email")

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

        def _parse_invited_by_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        invited_by_id = _parse_invited_by_id(d.pop("invited_by_id", UNSET))

        def _parse_accepted_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                accepted_at_type_0 = datetime.datetime.fromisoformat(data)

                return accepted_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        accepted_at = _parse_accepted_at(d.pop("accepted_at", UNSET))

        def _parse_user_full_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        user_full_name = _parse_user_full_name(d.pop("user_full_name", UNSET))

        membership_with_user_response = cls(
            id=id,
            organization_id=organization_id,
            invited_at=invited_at,
            is_pending=is_pending,
            user_email=user_email,
            role=role,
            user_id=user_id,
            invited_by_id=invited_by_id,
            accepted_at=accepted_at,
            user_full_name=user_full_name,
        )

        membership_with_user_response.additional_properties = d
        return membership_with_user_response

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
