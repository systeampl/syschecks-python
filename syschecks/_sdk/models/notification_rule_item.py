from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="NotificationRuleItem")


@_attrs_define
class NotificationRuleItem:
    """
    Attributes:
        contact_method_id (int):
        delay_seconds (int | Unset):  Default: 0.
        priority (int | Unset):  Default: 0.
        urgency (str | Unset):  Default: 'high'.
    """

    contact_method_id: int
    delay_seconds: int | Unset = 0
    priority: int | Unset = 0
    urgency: str | Unset = "high"
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        contact_method_id = self.contact_method_id

        delay_seconds = self.delay_seconds

        priority = self.priority

        urgency = self.urgency

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "contact_method_id": contact_method_id,
            }
        )
        if delay_seconds is not UNSET:
            field_dict["delay_seconds"] = delay_seconds
        if priority is not UNSET:
            field_dict["priority"] = priority
        if urgency is not UNSET:
            field_dict["urgency"] = urgency

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        contact_method_id = d.pop("contact_method_id")

        delay_seconds = d.pop("delay_seconds", UNSET)

        priority = d.pop("priority", UNSET)

        urgency = d.pop("urgency", UNSET)

        notification_rule_item = cls(
            contact_method_id=contact_method_id,
            delay_seconds=delay_seconds,
            priority=priority,
            urgency=urgency,
        )

        notification_rule_item.additional_properties = d
        return notification_rule_item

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
