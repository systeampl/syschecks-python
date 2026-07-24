from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.org_role import OrgRole
from ..types import UNSET, Unset

T = TypeVar("T", bound="PersonalAccessTokenCreate")


@_attrs_define
class PersonalAccessTokenCreate:
    """Create a new Personal Access Token.

    Attributes:
        name (str):
        expires_in (None | str | Unset):
        org_role (None | OrgRole | Unset):
    """

    name: str
    expires_in: None | str | Unset = UNSET
    org_role: None | OrgRole | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        expires_in: None | str | Unset
        if isinstance(self.expires_in, Unset):
            expires_in = UNSET
        else:
            expires_in = self.expires_in

        org_role: None | str | Unset
        if isinstance(self.org_role, Unset):
            org_role = UNSET
        elif isinstance(self.org_role, OrgRole):
            org_role = self.org_role.value
        else:
            org_role = self.org_role

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
            }
        )
        if expires_in is not UNSET:
            field_dict["expires_in"] = expires_in
        if org_role is not UNSET:
            field_dict["org_role"] = org_role

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        name = d.pop("name")

        def _parse_expires_in(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        expires_in = _parse_expires_in(d.pop("expires_in", UNSET))

        def _parse_org_role(data: object) -> None | OrgRole | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                org_role_type_0 = OrgRole(data)

                return org_role_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | OrgRole | Unset, data)

        org_role = _parse_org_role(d.pop("org_role", UNSET))

        personal_access_token_create = cls(
            name=name,
            expires_in=expires_in,
            org_role=org_role,
        )

        personal_access_token_create.additional_properties = d
        return personal_access_token_create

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
