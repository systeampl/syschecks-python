from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.sso_provider_type import SSOProviderType
from ..types import UNSET, Unset

T = TypeVar("T", bound="SSOProviderResponse")


@_attrs_define
class SSOProviderResponse:
    """Public SSO provider info (no secrets).

    Attributes:
        id (int):
        type_ (SSOProviderType):
        name (str):
        slug (str):
        is_enabled (bool):
        organization_id (int | None | Unset):
    """

    id: int
    type_: SSOProviderType
    name: str
    slug: str
    is_enabled: bool
    organization_id: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        type_ = self.type_.value

        name = self.name

        slug = self.slug

        is_enabled = self.is_enabled

        organization_id: int | None | Unset
        if isinstance(self.organization_id, Unset):
            organization_id = UNSET
        else:
            organization_id = self.organization_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "type": type_,
                "name": name,
                "slug": slug,
                "is_enabled": is_enabled,
            }
        )
        if organization_id is not UNSET:
            field_dict["organization_id"] = organization_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        type_ = SSOProviderType(d.pop("type"))

        name = d.pop("name")

        slug = d.pop("slug")

        is_enabled = d.pop("is_enabled")

        def _parse_organization_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        organization_id = _parse_organization_id(d.pop("organization_id", UNSET))

        sso_provider_response = cls(
            id=id,
            type_=type_,
            name=name,
            slug=slug,
            is_enabled=is_enabled,
            organization_id=organization_id,
        )

        sso_provider_response.additional_properties = d
        return sso_provider_response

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
