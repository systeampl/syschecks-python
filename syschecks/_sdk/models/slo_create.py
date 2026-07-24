from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="SLOCreate")


@_attrs_define
class SLOCreate:
    """
    Attributes:
        sli_type (str | Unset):  Default: 'availability'.
        target_percentage (float | Unset):  Default: 99.9.
        window_days (int | Unset):  Default: 30.
        latency_threshold_ms (int | None | Unset):
        notify_on_budget_warn (bool | Unset):  Default: True.
        budget_warn_pct (float | Unset):  Default: 20.0.
        notify_on_budget_exhausted (bool | Unset):  Default: True.
        burn_rate_alert_enabled (bool | Unset):  Default: False.
        burn_rate_threshold (float | Unset):  Default: 14.4.
        burn_rate_window_minutes (int | Unset):  Default: 60.
    """

    sli_type: str | Unset = "availability"
    target_percentage: float | Unset = 99.9
    window_days: int | Unset = 30
    latency_threshold_ms: int | None | Unset = UNSET
    notify_on_budget_warn: bool | Unset = True
    budget_warn_pct: float | Unset = 20.0
    notify_on_budget_exhausted: bool | Unset = True
    burn_rate_alert_enabled: bool | Unset = False
    burn_rate_threshold: float | Unset = 14.4
    burn_rate_window_minutes: int | Unset = 60
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        sli_type = self.sli_type

        target_percentage = self.target_percentage

        window_days = self.window_days

        latency_threshold_ms: int | None | Unset
        if isinstance(self.latency_threshold_ms, Unset):
            latency_threshold_ms = UNSET
        else:
            latency_threshold_ms = self.latency_threshold_ms

        notify_on_budget_warn = self.notify_on_budget_warn

        budget_warn_pct = self.budget_warn_pct

        notify_on_budget_exhausted = self.notify_on_budget_exhausted

        burn_rate_alert_enabled = self.burn_rate_alert_enabled

        burn_rate_threshold = self.burn_rate_threshold

        burn_rate_window_minutes = self.burn_rate_window_minutes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if sli_type is not UNSET:
            field_dict["sli_type"] = sli_type
        if target_percentage is not UNSET:
            field_dict["target_percentage"] = target_percentage
        if window_days is not UNSET:
            field_dict["window_days"] = window_days
        if latency_threshold_ms is not UNSET:
            field_dict["latency_threshold_ms"] = latency_threshold_ms
        if notify_on_budget_warn is not UNSET:
            field_dict["notify_on_budget_warn"] = notify_on_budget_warn
        if budget_warn_pct is not UNSET:
            field_dict["budget_warn_pct"] = budget_warn_pct
        if notify_on_budget_exhausted is not UNSET:
            field_dict["notify_on_budget_exhausted"] = notify_on_budget_exhausted
        if burn_rate_alert_enabled is not UNSET:
            field_dict["burn_rate_alert_enabled"] = burn_rate_alert_enabled
        if burn_rate_threshold is not UNSET:
            field_dict["burn_rate_threshold"] = burn_rate_threshold
        if burn_rate_window_minutes is not UNSET:
            field_dict["burn_rate_window_minutes"] = burn_rate_window_minutes

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        sli_type = d.pop("sli_type", UNSET)

        target_percentage = d.pop("target_percentage", UNSET)

        window_days = d.pop("window_days", UNSET)

        def _parse_latency_threshold_ms(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        latency_threshold_ms = _parse_latency_threshold_ms(
            d.pop("latency_threshold_ms", UNSET)
        )

        notify_on_budget_warn = d.pop("notify_on_budget_warn", UNSET)

        budget_warn_pct = d.pop("budget_warn_pct", UNSET)

        notify_on_budget_exhausted = d.pop("notify_on_budget_exhausted", UNSET)

        burn_rate_alert_enabled = d.pop("burn_rate_alert_enabled", UNSET)

        burn_rate_threshold = d.pop("burn_rate_threshold", UNSET)

        burn_rate_window_minutes = d.pop("burn_rate_window_minutes", UNSET)

        slo_create = cls(
            sli_type=sli_type,
            target_percentage=target_percentage,
            window_days=window_days,
            latency_threshold_ms=latency_threshold_ms,
            notify_on_budget_warn=notify_on_budget_warn,
            budget_warn_pct=budget_warn_pct,
            notify_on_budget_exhausted=notify_on_budget_exhausted,
            burn_rate_alert_enabled=burn_rate_alert_enabled,
            burn_rate_threshold=burn_rate_threshold,
            burn_rate_window_minutes=burn_rate_window_minutes,
        )

        slo_create.additional_properties = d
        return slo_create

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
