from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

T = TypeVar("T", bound="SLOBudgetDetail")


@_attrs_define
class SLOBudgetDetail:
    """
    Attributes:
        consumed_minutes (float):
        remaining_minutes (float):
        remaining_percentage (float):
        total_minutes (float):
    """

    consumed_minutes: float
    remaining_minutes: float
    remaining_percentage: float
    total_minutes: float
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        consumed_minutes = self.consumed_minutes

        remaining_minutes = self.remaining_minutes

        remaining_percentage = self.remaining_percentage

        total_minutes = self.total_minutes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "consumed_minutes": consumed_minutes,
                "remaining_minutes": remaining_minutes,
                "remaining_percentage": remaining_percentage,
                "total_minutes": total_minutes,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        consumed_minutes = d.pop("consumed_minutes")

        remaining_minutes = d.pop("remaining_minutes")

        remaining_percentage = d.pop("remaining_percentage")

        total_minutes = d.pop("total_minutes")

        slo_budget_detail = cls(
            consumed_minutes=consumed_minutes,
            remaining_minutes=remaining_minutes,
            remaining_percentage=remaining_percentage,
            total_minutes=total_minutes,
        )

        slo_budget_detail.additional_properties = d
        return slo_budget_detail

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
