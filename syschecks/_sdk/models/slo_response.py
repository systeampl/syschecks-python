from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SLOResponse")


@_attrs_define
class SLOResponse:
    """
    Attributes:
        budget_warn_pct (float):
        burn_rate_alert_enabled (bool):
        burn_rate_threshold (float):
        burn_rate_window_minutes (int):
        check_id (int):
        id (int):
        is_active (bool):
        notify_on_budget_exhausted (bool):
        notify_on_budget_warn (bool):
        sli_type (str):
        target_percentage (float):
        window_days (int):
        alerts_acknowledged_at (None | str | Unset):
        budget_remaining_pct (float | None | Unset):
        burn_rate_alert_active (bool | Unset):  Default: False.
        created_at (None | str | Unset):
        current_burn_rate (float | None | Unset):
        current_uptime_pct (float | None | Unset):
        exhausted_alert_active (bool | Unset):  Default: False.
        last_computed_at (None | str | Unset):
        latency_threshold_ms (int | None | Unset):
        meets_target (bool | None | Unset):
        updated_at (None | str | Unset):
        warn_alert_active (bool | Unset):  Default: False.
    """

    budget_warn_pct: float
    burn_rate_alert_enabled: bool
    burn_rate_threshold: float
    burn_rate_window_minutes: int
    check_id: int
    id: int
    is_active: bool
    notify_on_budget_exhausted: bool
    notify_on_budget_warn: bool
    sli_type: str
    target_percentage: float
    window_days: int
    alerts_acknowledged_at: None | str | Unset = UNSET
    budget_remaining_pct: float | None | Unset = UNSET
    burn_rate_alert_active: bool | Unset = False
    created_at: None | str | Unset = UNSET
    current_burn_rate: float | None | Unset = UNSET
    current_uptime_pct: float | None | Unset = UNSET
    exhausted_alert_active: bool | Unset = False
    last_computed_at: None | str | Unset = UNSET
    latency_threshold_ms: int | None | Unset = UNSET
    meets_target: bool | None | Unset = UNSET
    updated_at: None | str | Unset = UNSET
    warn_alert_active: bool | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        budget_warn_pct = self.budget_warn_pct

        burn_rate_alert_enabled = self.burn_rate_alert_enabled

        burn_rate_threshold = self.burn_rate_threshold

        burn_rate_window_minutes = self.burn_rate_window_minutes

        check_id = self.check_id

        id = self.id

        is_active = self.is_active

        notify_on_budget_exhausted = self.notify_on_budget_exhausted

        notify_on_budget_warn = self.notify_on_budget_warn

        sli_type = self.sli_type

        target_percentage = self.target_percentage

        window_days = self.window_days

        alerts_acknowledged_at: None | str | Unset
        if isinstance(self.alerts_acknowledged_at, Unset):
            alerts_acknowledged_at = UNSET
        else:
            alerts_acknowledged_at = self.alerts_acknowledged_at

        budget_remaining_pct: float | None | Unset
        if isinstance(self.budget_remaining_pct, Unset):
            budget_remaining_pct = UNSET
        else:
            budget_remaining_pct = self.budget_remaining_pct

        burn_rate_alert_active = self.burn_rate_alert_active

        created_at: None | str | Unset
        if isinstance(self.created_at, Unset):
            created_at = UNSET
        else:
            created_at = self.created_at

        current_burn_rate: float | None | Unset
        if isinstance(self.current_burn_rate, Unset):
            current_burn_rate = UNSET
        else:
            current_burn_rate = self.current_burn_rate

        current_uptime_pct: float | None | Unset
        if isinstance(self.current_uptime_pct, Unset):
            current_uptime_pct = UNSET
        else:
            current_uptime_pct = self.current_uptime_pct

        exhausted_alert_active = self.exhausted_alert_active

        last_computed_at: None | str | Unset
        if isinstance(self.last_computed_at, Unset):
            last_computed_at = UNSET
        else:
            last_computed_at = self.last_computed_at

        latency_threshold_ms: int | None | Unset
        if isinstance(self.latency_threshold_ms, Unset):
            latency_threshold_ms = UNSET
        else:
            latency_threshold_ms = self.latency_threshold_ms

        meets_target: bool | None | Unset
        if isinstance(self.meets_target, Unset):
            meets_target = UNSET
        else:
            meets_target = self.meets_target

        updated_at: None | str | Unset
        if isinstance(self.updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = self.updated_at

        warn_alert_active = self.warn_alert_active

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "budget_warn_pct": budget_warn_pct,
                "burn_rate_alert_enabled": burn_rate_alert_enabled,
                "burn_rate_threshold": burn_rate_threshold,
                "burn_rate_window_minutes": burn_rate_window_minutes,
                "check_id": check_id,
                "id": id,
                "is_active": is_active,
                "notify_on_budget_exhausted": notify_on_budget_exhausted,
                "notify_on_budget_warn": notify_on_budget_warn,
                "sli_type": sli_type,
                "target_percentage": target_percentage,
                "window_days": window_days,
            }
        )
        if alerts_acknowledged_at is not UNSET:
            field_dict["alerts_acknowledged_at"] = alerts_acknowledged_at
        if budget_remaining_pct is not UNSET:
            field_dict["budget_remaining_pct"] = budget_remaining_pct
        if burn_rate_alert_active is not UNSET:
            field_dict["burn_rate_alert_active"] = burn_rate_alert_active
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if current_burn_rate is not UNSET:
            field_dict["current_burn_rate"] = current_burn_rate
        if current_uptime_pct is not UNSET:
            field_dict["current_uptime_pct"] = current_uptime_pct
        if exhausted_alert_active is not UNSET:
            field_dict["exhausted_alert_active"] = exhausted_alert_active
        if last_computed_at is not UNSET:
            field_dict["last_computed_at"] = last_computed_at
        if latency_threshold_ms is not UNSET:
            field_dict["latency_threshold_ms"] = latency_threshold_ms
        if meets_target is not UNSET:
            field_dict["meets_target"] = meets_target
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if warn_alert_active is not UNSET:
            field_dict["warn_alert_active"] = warn_alert_active

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        budget_warn_pct = d.pop("budget_warn_pct")

        burn_rate_alert_enabled = d.pop("burn_rate_alert_enabled")

        burn_rate_threshold = d.pop("burn_rate_threshold")

        burn_rate_window_minutes = d.pop("burn_rate_window_minutes")

        check_id = d.pop("check_id")

        id = d.pop("id")

        is_active = d.pop("is_active")

        notify_on_budget_exhausted = d.pop("notify_on_budget_exhausted")

        notify_on_budget_warn = d.pop("notify_on_budget_warn")

        sli_type = d.pop("sli_type")

        target_percentage = d.pop("target_percentage")

        window_days = d.pop("window_days")

        def _parse_alerts_acknowledged_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        alerts_acknowledged_at = _parse_alerts_acknowledged_at(
            d.pop("alerts_acknowledged_at", UNSET)
        )

        def _parse_budget_remaining_pct(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        budget_remaining_pct = _parse_budget_remaining_pct(
            d.pop("budget_remaining_pct", UNSET)
        )

        burn_rate_alert_active = d.pop("burn_rate_alert_active", UNSET)

        def _parse_created_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        created_at = _parse_created_at(d.pop("created_at", UNSET))

        def _parse_current_burn_rate(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        current_burn_rate = _parse_current_burn_rate(d.pop("current_burn_rate", UNSET))

        def _parse_current_uptime_pct(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        current_uptime_pct = _parse_current_uptime_pct(
            d.pop("current_uptime_pct", UNSET)
        )

        exhausted_alert_active = d.pop("exhausted_alert_active", UNSET)

        def _parse_last_computed_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        last_computed_at = _parse_last_computed_at(d.pop("last_computed_at", UNSET))

        def _parse_latency_threshold_ms(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        latency_threshold_ms = _parse_latency_threshold_ms(
            d.pop("latency_threshold_ms", UNSET)
        )

        def _parse_meets_target(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        meets_target = _parse_meets_target(d.pop("meets_target", UNSET))

        def _parse_updated_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        updated_at = _parse_updated_at(d.pop("updated_at", UNSET))

        warn_alert_active = d.pop("warn_alert_active", UNSET)

        slo_response = cls(
            budget_warn_pct=budget_warn_pct,
            burn_rate_alert_enabled=burn_rate_alert_enabled,
            burn_rate_threshold=burn_rate_threshold,
            burn_rate_window_minutes=burn_rate_window_minutes,
            check_id=check_id,
            id=id,
            is_active=is_active,
            notify_on_budget_exhausted=notify_on_budget_exhausted,
            notify_on_budget_warn=notify_on_budget_warn,
            sli_type=sli_type,
            target_percentage=target_percentage,
            window_days=window_days,
            alerts_acknowledged_at=alerts_acknowledged_at,
            budget_remaining_pct=budget_remaining_pct,
            burn_rate_alert_active=burn_rate_alert_active,
            created_at=created_at,
            current_burn_rate=current_burn_rate,
            current_uptime_pct=current_uptime_pct,
            exhausted_alert_active=exhausted_alert_active,
            last_computed_at=last_computed_at,
            latency_threshold_ms=latency_threshold_ms,
            meets_target=meets_target,
            updated_at=updated_at,
            warn_alert_active=warn_alert_active,
        )

        slo_response.additional_properties = d
        return slo_response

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
