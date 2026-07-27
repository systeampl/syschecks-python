from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="SLOResponse")


@_attrs_define
class SLOResponse:
    """
    Attributes:
        id (int):
        check_id (int):
        sli_type (str):
        target_percentage (float):
        window_days (int):
        is_active (bool):
        notify_on_budget_warn (bool):
        budget_warn_pct (float):
        notify_on_budget_exhausted (bool):
        burn_rate_alert_enabled (bool):
        burn_rate_threshold (float):
        burn_rate_window_minutes (int):
        latency_threshold_ms (int | None | Unset):
        current_uptime_pct (float | None | Unset):
        budget_remaining_pct (float | None | Unset):
        current_burn_rate (float | None | Unset):
        last_computed_at (datetime.datetime | None | Unset):
        created_at (datetime.datetime | None | Unset):
        updated_at (datetime.datetime | None | Unset):
    """

    id: int
    check_id: int
    sli_type: str
    target_percentage: float
    window_days: int
    is_active: bool
    notify_on_budget_warn: bool
    budget_warn_pct: float
    notify_on_budget_exhausted: bool
    burn_rate_alert_enabled: bool
    burn_rate_threshold: float
    burn_rate_window_minutes: int
    latency_threshold_ms: int | None | Unset = UNSET
    current_uptime_pct: float | None | Unset = UNSET
    budget_remaining_pct: float | None | Unset = UNSET
    current_burn_rate: float | None | Unset = UNSET
    last_computed_at: datetime.datetime | None | Unset = UNSET
    created_at: datetime.datetime | None | Unset = UNSET
    updated_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        check_id = self.check_id

        sli_type = self.sli_type

        target_percentage = self.target_percentage

        window_days = self.window_days

        is_active = self.is_active

        notify_on_budget_warn = self.notify_on_budget_warn

        budget_warn_pct = self.budget_warn_pct

        notify_on_budget_exhausted = self.notify_on_budget_exhausted

        burn_rate_alert_enabled = self.burn_rate_alert_enabled

        burn_rate_threshold = self.burn_rate_threshold

        burn_rate_window_minutes = self.burn_rate_window_minutes

        latency_threshold_ms: int | None | Unset
        if isinstance(self.latency_threshold_ms, Unset):
            latency_threshold_ms = UNSET
        else:
            latency_threshold_ms = self.latency_threshold_ms

        current_uptime_pct: float | None | Unset
        if isinstance(self.current_uptime_pct, Unset):
            current_uptime_pct = UNSET
        else:
            current_uptime_pct = self.current_uptime_pct

        budget_remaining_pct: float | None | Unset
        if isinstance(self.budget_remaining_pct, Unset):
            budget_remaining_pct = UNSET
        else:
            budget_remaining_pct = self.budget_remaining_pct

        current_burn_rate: float | None | Unset
        if isinstance(self.current_burn_rate, Unset):
            current_burn_rate = UNSET
        else:
            current_burn_rate = self.current_burn_rate

        last_computed_at: None | str | Unset
        if isinstance(self.last_computed_at, Unset):
            last_computed_at = UNSET
        elif isinstance(self.last_computed_at, datetime.datetime):
            last_computed_at = self.last_computed_at.isoformat()
        else:
            last_computed_at = self.last_computed_at

        created_at: None | str | Unset
        if isinstance(self.created_at, Unset):
            created_at = UNSET
        elif isinstance(self.created_at, datetime.datetime):
            created_at = self.created_at.isoformat()
        else:
            created_at = self.created_at

        updated_at: None | str | Unset
        if isinstance(self.updated_at, Unset):
            updated_at = UNSET
        elif isinstance(self.updated_at, datetime.datetime):
            updated_at = self.updated_at.isoformat()
        else:
            updated_at = self.updated_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "check_id": check_id,
                "sli_type": sli_type,
                "target_percentage": target_percentage,
                "window_days": window_days,
                "is_active": is_active,
                "notify_on_budget_warn": notify_on_budget_warn,
                "budget_warn_pct": budget_warn_pct,
                "notify_on_budget_exhausted": notify_on_budget_exhausted,
                "burn_rate_alert_enabled": burn_rate_alert_enabled,
                "burn_rate_threshold": burn_rate_threshold,
                "burn_rate_window_minutes": burn_rate_window_minutes,
            }
        )
        if latency_threshold_ms is not UNSET:
            field_dict["latency_threshold_ms"] = latency_threshold_ms
        if current_uptime_pct is not UNSET:
            field_dict["current_uptime_pct"] = current_uptime_pct
        if budget_remaining_pct is not UNSET:
            field_dict["budget_remaining_pct"] = budget_remaining_pct
        if current_burn_rate is not UNSET:
            field_dict["current_burn_rate"] = current_burn_rate
        if last_computed_at is not UNSET:
            field_dict["last_computed_at"] = last_computed_at
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        check_id = d.pop("check_id")

        sli_type = d.pop("sli_type")

        target_percentage = d.pop("target_percentage")

        window_days = d.pop("window_days")

        is_active = d.pop("is_active")

        notify_on_budget_warn = d.pop("notify_on_budget_warn")

        budget_warn_pct = d.pop("budget_warn_pct")

        notify_on_budget_exhausted = d.pop("notify_on_budget_exhausted")

        burn_rate_alert_enabled = d.pop("burn_rate_alert_enabled")

        burn_rate_threshold = d.pop("burn_rate_threshold")

        burn_rate_window_minutes = d.pop("burn_rate_window_minutes")

        def _parse_latency_threshold_ms(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        latency_threshold_ms = _parse_latency_threshold_ms(
            d.pop("latency_threshold_ms", UNSET)
        )

        def _parse_current_uptime_pct(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        current_uptime_pct = _parse_current_uptime_pct(
            d.pop("current_uptime_pct", UNSET)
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

        def _parse_current_burn_rate(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        current_burn_rate = _parse_current_burn_rate(d.pop("current_burn_rate", UNSET))

        def _parse_last_computed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_computed_at_type_0 = datetime.datetime.fromisoformat(data)

                return last_computed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_computed_at = _parse_last_computed_at(d.pop("last_computed_at", UNSET))

        def _parse_created_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                created_at_type_0 = datetime.datetime.fromisoformat(data)

                return created_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        created_at = _parse_created_at(d.pop("created_at", UNSET))

        def _parse_updated_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_at_type_0 = datetime.datetime.fromisoformat(data)

                return updated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        updated_at = _parse_updated_at(d.pop("updated_at", UNSET))

        slo_response = cls(
            id=id,
            check_id=check_id,
            sli_type=sli_type,
            target_percentage=target_percentage,
            window_days=window_days,
            is_active=is_active,
            notify_on_budget_warn=notify_on_budget_warn,
            budget_warn_pct=budget_warn_pct,
            notify_on_budget_exhausted=notify_on_budget_exhausted,
            burn_rate_alert_enabled=burn_rate_alert_enabled,
            burn_rate_threshold=burn_rate_threshold,
            burn_rate_window_minutes=burn_rate_window_minutes,
            latency_threshold_ms=latency_threshold_ms,
            current_uptime_pct=current_uptime_pct,
            budget_remaining_pct=budget_remaining_pct,
            current_burn_rate=current_burn_rate,
            last_computed_at=last_computed_at,
            created_at=created_at,
            updated_at=updated_at,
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
