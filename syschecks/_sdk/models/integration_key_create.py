from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="IntegrationKeyCreate")


@_attrs_define
class IntegrationKeyCreate:
    """
    Attributes:
        name (str):
        escalation_policy_id (int):
        grouping_type (str | Unset):  Default: 'none'.
        grouping_window_seconds (int | Unset):  Default: 300.
    """

    name: str
    escalation_policy_id: int
    grouping_type: str | Unset = "none"
    grouping_window_seconds: int | Unset = 300
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        escalation_policy_id = self.escalation_policy_id

        grouping_type = self.grouping_type

        grouping_window_seconds = self.grouping_window_seconds

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "escalation_policy_id": escalation_policy_id,
            }
        )
        if grouping_type is not UNSET:
            field_dict["grouping_type"] = grouping_type
        if grouping_window_seconds is not UNSET:
            field_dict["grouping_window_seconds"] = grouping_window_seconds

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        name = d.pop("name")

        escalation_policy_id = d.pop("escalation_policy_id")

        grouping_type = d.pop("grouping_type", UNSET)

        grouping_window_seconds = d.pop("grouping_window_seconds", UNSET)

        integration_key_create = cls(
            name=name,
            escalation_policy_id=escalation_policy_id,
            grouping_type=grouping_type,
            grouping_window_seconds=grouping_window_seconds,
        )

        integration_key_create.additional_properties = d
        return integration_key_create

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
