from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="SLOSummaryItem")


@_attrs_define
class SLOSummaryItem:
    """
    Attributes:
        check_id (int):
        check_name (str):
        slo_met (bool):
        budget_remaining_pct (float | None | Unset):
        target_percentage (float | None | Unset):
        current_uptime_pct (float | None | Unset):
        window_days (int | None | Unset):
    """

    check_id: int
    check_name: str
    slo_met: bool
    budget_remaining_pct: float | None | Unset = UNSET
    target_percentage: float | None | Unset = UNSET
    current_uptime_pct: float | None | Unset = UNSET
    window_days: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        check_id = self.check_id

        check_name = self.check_name

        slo_met = self.slo_met

        budget_remaining_pct: float | None | Unset
        if isinstance(self.budget_remaining_pct, Unset):
            budget_remaining_pct = UNSET
        else:
            budget_remaining_pct = self.budget_remaining_pct

        target_percentage: float | None | Unset
        if isinstance(self.target_percentage, Unset):
            target_percentage = UNSET
        else:
            target_percentage = self.target_percentage

        current_uptime_pct: float | None | Unset
        if isinstance(self.current_uptime_pct, Unset):
            current_uptime_pct = UNSET
        else:
            current_uptime_pct = self.current_uptime_pct

        window_days: int | None | Unset
        if isinstance(self.window_days, Unset):
            window_days = UNSET
        else:
            window_days = self.window_days

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "check_id": check_id,
                "check_name": check_name,
                "slo_met": slo_met,
            }
        )
        if budget_remaining_pct is not UNSET:
            field_dict["budget_remaining_pct"] = budget_remaining_pct
        if target_percentage is not UNSET:
            field_dict["target_percentage"] = target_percentage
        if current_uptime_pct is not UNSET:
            field_dict["current_uptime_pct"] = current_uptime_pct
        if window_days is not UNSET:
            field_dict["window_days"] = window_days

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        check_id = d.pop("check_id")

        check_name = d.pop("check_name")

        slo_met = d.pop("slo_met")

        def _parse_budget_remaining_pct(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        budget_remaining_pct = _parse_budget_remaining_pct(
            d.pop("budget_remaining_pct", UNSET)
        )

        def _parse_target_percentage(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        target_percentage = _parse_target_percentage(d.pop("target_percentage", UNSET))

        def _parse_current_uptime_pct(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        current_uptime_pct = _parse_current_uptime_pct(
            d.pop("current_uptime_pct", UNSET)
        )

        def _parse_window_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        window_days = _parse_window_days(d.pop("window_days", UNSET))

        slo_summary_item = cls(
            check_id=check_id,
            check_name=check_name,
            slo_met=slo_met,
            budget_remaining_pct=budget_remaining_pct,
            target_percentage=target_percentage,
            current_uptime_pct=current_uptime_pct,
            window_days=window_days,
        )

        slo_summary_item.additional_properties = d
        return slo_summary_item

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
