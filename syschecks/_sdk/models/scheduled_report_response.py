from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="ScheduledReportResponse")


@_attrs_define
class ScheduledReportResponse:
    """
    Attributes:
        email_recipients (str):
        format_ (str):
        id (int):
        is_active (bool):
        name (str):
        period (str):
        schedule (str):
        scope (str):
        scope_id (int):
        send_hour (int):
        send_weekday (int):
        created_at (None | str | Unset):
        last_error (None | str | Unset):
        last_run_at (None | str | Unset):
        next_run_at (None | str | Unset):
        scope_check_ids (list[int] | None | Unset):
        scope_name (None | str | Unset):
    """

    email_recipients: str
    format_: str
    id: int
    is_active: bool
    name: str
    period: str
    schedule: str
    scope: str
    scope_id: int
    send_hour: int
    send_weekday: int
    created_at: None | str | Unset = UNSET
    last_error: None | str | Unset = UNSET
    last_run_at: None | str | Unset = UNSET
    next_run_at: None | str | Unset = UNSET
    scope_check_ids: list[int] | None | Unset = UNSET
    scope_name: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        email_recipients = self.email_recipients

        format_ = self.format_

        id = self.id

        is_active = self.is_active

        name = self.name

        period = self.period

        schedule = self.schedule

        scope = self.scope

        scope_id = self.scope_id

        send_hour = self.send_hour

        send_weekday = self.send_weekday

        created_at: None | str | Unset
        if isinstance(self.created_at, Unset):
            created_at = UNSET
        else:
            created_at = self.created_at

        last_error: None | str | Unset
        if isinstance(self.last_error, Unset):
            last_error = UNSET
        else:
            last_error = self.last_error

        last_run_at: None | str | Unset
        if isinstance(self.last_run_at, Unset):
            last_run_at = UNSET
        else:
            last_run_at = self.last_run_at

        next_run_at: None | str | Unset
        if isinstance(self.next_run_at, Unset):
            next_run_at = UNSET
        else:
            next_run_at = self.next_run_at

        scope_check_ids: list[int] | None | Unset
        if isinstance(self.scope_check_ids, Unset):
            scope_check_ids = UNSET
        elif isinstance(self.scope_check_ids, list):
            scope_check_ids = self.scope_check_ids

        else:
            scope_check_ids = self.scope_check_ids

        scope_name: None | str | Unset
        if isinstance(self.scope_name, Unset):
            scope_name = UNSET
        else:
            scope_name = self.scope_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "email_recipients": email_recipients,
                "format": format_,
                "id": id,
                "is_active": is_active,
                "name": name,
                "period": period,
                "schedule": schedule,
                "scope": scope,
                "scope_id": scope_id,
                "send_hour": send_hour,
                "send_weekday": send_weekday,
            }
        )
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if last_error is not UNSET:
            field_dict["last_error"] = last_error
        if last_run_at is not UNSET:
            field_dict["last_run_at"] = last_run_at
        if next_run_at is not UNSET:
            field_dict["next_run_at"] = next_run_at
        if scope_check_ids is not UNSET:
            field_dict["scope_check_ids"] = scope_check_ids
        if scope_name is not UNSET:
            field_dict["scope_name"] = scope_name

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        email_recipients = d.pop("email_recipients")

        format_ = d.pop("format")

        id = d.pop("id")

        is_active = d.pop("is_active")

        name = d.pop("name")

        period = d.pop("period")

        schedule = d.pop("schedule")

        scope = d.pop("scope")

        scope_id = d.pop("scope_id")

        send_hour = d.pop("send_hour")

        send_weekday = d.pop("send_weekday")

        def _parse_created_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        created_at = _parse_created_at(d.pop("created_at", UNSET))

        def _parse_last_error(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        last_error = _parse_last_error(d.pop("last_error", UNSET))

        def _parse_last_run_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        last_run_at = _parse_last_run_at(d.pop("last_run_at", UNSET))

        def _parse_next_run_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        next_run_at = _parse_next_run_at(d.pop("next_run_at", UNSET))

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

        def _parse_scope_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        scope_name = _parse_scope_name(d.pop("scope_name", UNSET))

        scheduled_report_response = cls(
            email_recipients=email_recipients,
            format_=format_,
            id=id,
            is_active=is_active,
            name=name,
            period=period,
            schedule=schedule,
            scope=scope,
            scope_id=scope_id,
            send_hour=send_hour,
            send_weekday=send_weekday,
            created_at=created_at,
            last_error=last_error,
            last_run_at=last_run_at,
            next_run_at=next_run_at,
            scope_check_ids=scope_check_ids,
            scope_name=scope_name,
        )

        scheduled_report_response.additional_properties = d
        return scheduled_report_response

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
