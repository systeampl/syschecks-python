from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="SLOUpdate")


@_attrs_define
class SLOUpdate:
    """
    Attributes:
        budget_warn_pct (float | None | Unset):
        burn_rate_alert_enabled (bool | None | Unset):
        burn_rate_threshold (float | None | Unset):
        burn_rate_window_minutes (int | None | Unset):
        is_active (bool | None | Unset):
        latency_threshold_ms (int | None | Unset):
        notify_on_budget_exhausted (bool | None | Unset):
        notify_on_budget_warn (bool | None | Unset):
        target_percentage (float | None | Unset):
        window_days (int | None | Unset):
    """

    budget_warn_pct: float | None | Unset = UNSET
    burn_rate_alert_enabled: bool | None | Unset = UNSET
    burn_rate_threshold: float | None | Unset = UNSET
    burn_rate_window_minutes: int | None | Unset = UNSET
    is_active: bool | None | Unset = UNSET
    latency_threshold_ms: int | None | Unset = UNSET
    notify_on_budget_exhausted: bool | None | Unset = UNSET
    notify_on_budget_warn: bool | None | Unset = UNSET
    target_percentage: float | None | Unset = UNSET
    window_days: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        budget_warn_pct: float | None | Unset
        if isinstance(self.budget_warn_pct, Unset):
            budget_warn_pct = UNSET
        else:
            budget_warn_pct = self.budget_warn_pct

        burn_rate_alert_enabled: bool | None | Unset
        if isinstance(self.burn_rate_alert_enabled, Unset):
            burn_rate_alert_enabled = UNSET
        else:
            burn_rate_alert_enabled = self.burn_rate_alert_enabled

        burn_rate_threshold: float | None | Unset
        if isinstance(self.burn_rate_threshold, Unset):
            burn_rate_threshold = UNSET
        else:
            burn_rate_threshold = self.burn_rate_threshold

        burn_rate_window_minutes: int | None | Unset
        if isinstance(self.burn_rate_window_minutes, Unset):
            burn_rate_window_minutes = UNSET
        else:
            burn_rate_window_minutes = self.burn_rate_window_minutes

        is_active: bool | None | Unset
        if isinstance(self.is_active, Unset):
            is_active = UNSET
        else:
            is_active = self.is_active

        latency_threshold_ms: int | None | Unset
        if isinstance(self.latency_threshold_ms, Unset):
            latency_threshold_ms = UNSET
        else:
            latency_threshold_ms = self.latency_threshold_ms

        notify_on_budget_exhausted: bool | None | Unset
        if isinstance(self.notify_on_budget_exhausted, Unset):
            notify_on_budget_exhausted = UNSET
        else:
            notify_on_budget_exhausted = self.notify_on_budget_exhausted

        notify_on_budget_warn: bool | None | Unset
        if isinstance(self.notify_on_budget_warn, Unset):
            notify_on_budget_warn = UNSET
        else:
            notify_on_budget_warn = self.notify_on_budget_warn

        target_percentage: float | None | Unset
        if isinstance(self.target_percentage, Unset):
            target_percentage = UNSET
        else:
            target_percentage = self.target_percentage

        window_days: int | None | Unset
        if isinstance(self.window_days, Unset):
            window_days = UNSET
        else:
            window_days = self.window_days

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if budget_warn_pct is not UNSET:
            field_dict["budget_warn_pct"] = budget_warn_pct
        if burn_rate_alert_enabled is not UNSET:
            field_dict["burn_rate_alert_enabled"] = burn_rate_alert_enabled
        if burn_rate_threshold is not UNSET:
            field_dict["burn_rate_threshold"] = burn_rate_threshold
        if burn_rate_window_minutes is not UNSET:
            field_dict["burn_rate_window_minutes"] = burn_rate_window_minutes
        if is_active is not UNSET:
            field_dict["is_active"] = is_active
        if latency_threshold_ms is not UNSET:
            field_dict["latency_threshold_ms"] = latency_threshold_ms
        if notify_on_budget_exhausted is not UNSET:
            field_dict["notify_on_budget_exhausted"] = notify_on_budget_exhausted
        if notify_on_budget_warn is not UNSET:
            field_dict["notify_on_budget_warn"] = notify_on_budget_warn
        if target_percentage is not UNSET:
            field_dict["target_percentage"] = target_percentage
        if window_days is not UNSET:
            field_dict["window_days"] = window_days

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_budget_warn_pct(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        budget_warn_pct = _parse_budget_warn_pct(d.pop("budget_warn_pct", UNSET))

        def _parse_burn_rate_alert_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        burn_rate_alert_enabled = _parse_burn_rate_alert_enabled(
            d.pop("burn_rate_alert_enabled", UNSET)
        )

        def _parse_burn_rate_threshold(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        burn_rate_threshold = _parse_burn_rate_threshold(
            d.pop("burn_rate_threshold", UNSET)
        )

        def _parse_burn_rate_window_minutes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        burn_rate_window_minutes = _parse_burn_rate_window_minutes(
            d.pop("burn_rate_window_minutes", UNSET)
        )

        def _parse_is_active(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_active = _parse_is_active(d.pop("is_active", UNSET))

        def _parse_latency_threshold_ms(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        latency_threshold_ms = _parse_latency_threshold_ms(
            d.pop("latency_threshold_ms", UNSET)
        )

        def _parse_notify_on_budget_exhausted(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        notify_on_budget_exhausted = _parse_notify_on_budget_exhausted(
            d.pop("notify_on_budget_exhausted", UNSET)
        )

        def _parse_notify_on_budget_warn(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        notify_on_budget_warn = _parse_notify_on_budget_warn(
            d.pop("notify_on_budget_warn", UNSET)
        )

        def _parse_target_percentage(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        target_percentage = _parse_target_percentage(d.pop("target_percentage", UNSET))

        def _parse_window_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        window_days = _parse_window_days(d.pop("window_days", UNSET))

        slo_update = cls(
            budget_warn_pct=budget_warn_pct,
            burn_rate_alert_enabled=burn_rate_alert_enabled,
            burn_rate_threshold=burn_rate_threshold,
            burn_rate_window_minutes=burn_rate_window_minutes,
            is_active=is_active,
            latency_threshold_ms=latency_threshold_ms,
            notify_on_budget_exhausted=notify_on_budget_exhausted,
            notify_on_budget_warn=notify_on_budget_warn,
            target_percentage=target_percentage,
            window_days=window_days,
        )

        slo_update.additional_properties = d
        return slo_update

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
