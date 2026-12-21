from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.scheduled_report_update_period_type_0 import (
    ScheduledReportUpdatePeriodType0,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="ScheduledReportUpdate")


@_attrs_define
class ScheduledReportUpdate:
    """
    Attributes:
        email_recipients (None | str | Unset):
        format_ (None | str | Unset):
        is_active (bool | None | Unset):
        name (None | str | Unset):
        period (None | ScheduledReportUpdatePeriodType0 | Unset):
        schedule (None | str | Unset):
        scope (None | str | Unset):
        scope_check_ids (list[int] | None | Unset):
        scope_id (int | None | Unset):
        sections (list[str] | None | Unset):
        send_hour (int | None | Unset):
        send_weekday (int | None | Unset):
    """

    email_recipients: None | str | Unset = UNSET
    format_: None | str | Unset = UNSET
    is_active: bool | None | Unset = UNSET
    name: None | str | Unset = UNSET
    period: None | ScheduledReportUpdatePeriodType0 | Unset = UNSET
    schedule: None | str | Unset = UNSET
    scope: None | str | Unset = UNSET
    scope_check_ids: list[int] | None | Unset = UNSET
    scope_id: int | None | Unset = UNSET
    sections: list[str] | None | Unset = UNSET
    send_hour: int | None | Unset = UNSET
    send_weekday: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        email_recipients: None | str | Unset
        if isinstance(self.email_recipients, Unset):
            email_recipients = UNSET
        else:
            email_recipients = self.email_recipients

        format_: None | str | Unset
        if isinstance(self.format_, Unset):
            format_ = UNSET
        else:
            format_ = self.format_

        is_active: bool | None | Unset
        if isinstance(self.is_active, Unset):
            is_active = UNSET
        else:
            is_active = self.is_active

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        period: None | str | Unset
        if isinstance(self.period, Unset):
            period = UNSET
        elif isinstance(self.period, ScheduledReportUpdatePeriodType0):
            period = self.period.value
        else:
            period = self.period

        schedule: None | str | Unset
        if isinstance(self.schedule, Unset):
            schedule = UNSET
        else:
            schedule = self.schedule

        scope: None | str | Unset
        if isinstance(self.scope, Unset):
            scope = UNSET
        else:
            scope = self.scope

        scope_check_ids: list[int] | None | Unset
        if isinstance(self.scope_check_ids, Unset):
            scope_check_ids = UNSET
        elif isinstance(self.scope_check_ids, list):
            scope_check_ids = self.scope_check_ids

        else:
            scope_check_ids = self.scope_check_ids

        scope_id: int | None | Unset
        if isinstance(self.scope_id, Unset):
            scope_id = UNSET
        else:
            scope_id = self.scope_id

        sections: list[str] | None | Unset
        if isinstance(self.sections, Unset):
            sections = UNSET
        elif isinstance(self.sections, list):
            sections = self.sections

        else:
            sections = self.sections

        send_hour: int | None | Unset
        if isinstance(self.send_hour, Unset):
            send_hour = UNSET
        else:
            send_hour = self.send_hour

        send_weekday: int | None | Unset
        if isinstance(self.send_weekday, Unset):
            send_weekday = UNSET
        else:
            send_weekday = self.send_weekday

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if email_recipients is not UNSET:
            field_dict["email_recipients"] = email_recipients
        if format_ is not UNSET:
            field_dict["format"] = format_
        if is_active is not UNSET:
            field_dict["is_active"] = is_active
        if name is not UNSET:
            field_dict["name"] = name
        if period is not UNSET:
            field_dict["period"] = period
        if schedule is not UNSET:
            field_dict["schedule"] = schedule
        if scope is not UNSET:
            field_dict["scope"] = scope
        if scope_check_ids is not UNSET:
            field_dict["scope_check_ids"] = scope_check_ids
        if scope_id is not UNSET:
            field_dict["scope_id"] = scope_id
        if sections is not UNSET:
            field_dict["sections"] = sections
        if send_hour is not UNSET:
            field_dict["send_hour"] = send_hour
        if send_weekday is not UNSET:
            field_dict["send_weekday"] = send_weekday

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_email_recipients(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        email_recipients = _parse_email_recipients(d.pop("email_recipients", UNSET))

        def _parse_format_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        format_ = _parse_format_(d.pop("format", UNSET))

        def _parse_is_active(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_active = _parse_is_active(d.pop("is_active", UNSET))

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_period(
            data: object,
        ) -> None | ScheduledReportUpdatePeriodType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                period_type_0 = ScheduledReportUpdatePeriodType0(data)

                return period_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ScheduledReportUpdatePeriodType0 | Unset, data)

        period = _parse_period(d.pop("period", UNSET))

        def _parse_schedule(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        schedule = _parse_schedule(d.pop("schedule", UNSET))

        def _parse_scope(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        scope = _parse_scope(d.pop("scope", UNSET))

        def _parse_scope_check_ids(data: object) -> list[int] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                scope_check_ids_type_0 = cast(list[int], data)

                return scope_check_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int] | None | Unset, data)

        scope_check_ids = _parse_scope_check_ids(d.pop("scope_check_ids", UNSET))

        def _parse_scope_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        scope_id = _parse_scope_id(d.pop("scope_id", UNSET))

        def _parse_sections(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                sections_type_0 = cast(list[str], data)

                return sections_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        sections = _parse_sections(d.pop("sections", UNSET))

        def _parse_send_hour(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        send_hour = _parse_send_hour(d.pop("send_hour", UNSET))

        def _parse_send_weekday(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        send_weekday = _parse_send_weekday(d.pop("send_weekday", UNSET))

        scheduled_report_update = cls(
            email_recipients=email_recipients,
            format_=format_,
            is_active=is_active,
            name=name,
            period=period,
            schedule=schedule,
            scope=scope,
            scope_check_ids=scope_check_ids,
            scope_id=scope_id,
            sections=sections,
            send_hour=send_hour,
            send_weekday=send_weekday,
        )

        scheduled_report_update.additional_properties = d
        return scheduled_report_update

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
