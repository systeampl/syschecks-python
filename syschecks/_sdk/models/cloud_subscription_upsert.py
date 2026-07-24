from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="CloudSubscriptionUpsert")


@_attrs_define
class CloudSubscriptionUpsert:
    """
    Attributes:
        provider (str):
        notify_on_degraded (bool | Unset):  Default: True.
        notify_on_outage (bool | Unset):  Default: True.
        notify_on_recovery (bool | Unset):  Default: True.
    """

    provider: str
    notify_on_degraded: bool | Unset = True
    notify_on_outage: bool | Unset = True
    notify_on_recovery: bool | Unset = True
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        provider = self.provider

        notify_on_degraded = self.notify_on_degraded

        notify_on_outage = self.notify_on_outage

        notify_on_recovery = self.notify_on_recovery

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "provider": provider,
            }
        )
        if notify_on_degraded is not UNSET:
            field_dict["notify_on_degraded"] = notify_on_degraded
        if notify_on_outage is not UNSET:
            field_dict["notify_on_outage"] = notify_on_outage
        if notify_on_recovery is not UNSET:
            field_dict["notify_on_recovery"] = notify_on_recovery

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        provider = d.pop("provider")

        notify_on_degraded = d.pop("notify_on_degraded", UNSET)

        notify_on_outage = d.pop("notify_on_outage", UNSET)

        notify_on_recovery = d.pop("notify_on_recovery", UNSET)

        cloud_subscription_upsert = cls(
            provider=provider,
            notify_on_degraded=notify_on_degraded,
            notify_on_outage=notify_on_outage,
            notify_on_recovery=notify_on_recovery,
        )

        cloud_subscription_upsert.additional_properties = d
        return cloud_subscription_upsert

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
