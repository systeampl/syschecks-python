from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

T = TypeVar("T", bound="PushSubscriptionOut")


@_attrs_define
class PushSubscriptionOut:
    """
    Attributes:
        organization_id (int):
        organization_name (str):
        enabled (bool):
        critical_only (bool):
    """

    organization_id: int
    organization_name: str
    enabled: bool
    critical_only: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        organization_id = self.organization_id

        organization_name = self.organization_name

        enabled = self.enabled

        critical_only = self.critical_only

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "organization_id": organization_id,
                "organization_name": organization_name,
                "enabled": enabled,
                "critical_only": critical_only,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        organization_id = d.pop("organization_id")

        organization_name = d.pop("organization_name")

        enabled = d.pop("enabled")

        critical_only = d.pop("critical_only")

        push_subscription_out = cls(
            organization_id=organization_id,
            organization_name=organization_name,
            enabled=enabled,
            critical_only=critical_only,
        )

        push_subscription_out.additional_properties = d
        return push_subscription_out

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
