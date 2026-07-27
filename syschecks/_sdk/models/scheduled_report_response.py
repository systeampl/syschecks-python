from __future__ import annotations

import datetime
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
        id (int):
        name (str):
        scope (str):
        scope_id (int):
        format_ (str):
        period (str):
        schedule (str):
        send_hour (int):
        send_weekday (int):
        email_recipients (str):
        is_active (bool):
        scope_name (None | str | Unset):
        scope_check_ids (list[int] | None | Unset):
        last_run_at (datetime.datetime | None | Unset):
        next_run_at (datetime.datetime | None | Unset):
        last_error (None | str | Unset):
        created_at (datetime.datetime | None | Unset):
    """

    id: int
    name: str
    scope: str
    scope_id: int
    format_: str
    period: str
    schedule: str
    send_hour: int
    send_weekday: int
    email_recipients: str
    is_active: bool
    scope_name: None | str | Unset = UNSET
    scope_check_ids: list[int] | None | Unset = UNSET
    last_run_at: datetime.datetime | None | Unset = UNSET
    next_run_at: datetime.datetime | None | Unset = UNSET
    last_error: None | str | Unset = UNSET
    created_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        scope = self.scope

        scope_id = self.scope_id

        format_ = self.format_

        period = self.period

        schedule = self.schedule

        send_hour = self.send_hour

        send_weekday = self.send_weekday

        email_recipients = self.email_recipients

        is_active = self.is_active

        scope_name: None | str | Unset
        if isinstance(self.scope_name, Unset):
            scope_name = UNSET
        else:
            scope_name = self.scope_name

        scope_check_ids: list[int] | None | Unset
        if isinstance(self.scope_check_ids, Unset):
            scope_check_ids = UNSET
        elif isinstance(self.scope_check_ids, list):
            scope_check_ids = self.scope_check_ids

        else:
            scope_check_ids = self.scope_check_ids

        last_run_at: None | str | Unset
        if isinstance(self.last_run_at, Unset):
            last_run_at = UNSET
        elif isinstance(self.last_run_at, datetime.datetime):
            last_run_at = self.last_run_at.isoformat()
        else:
            last_run_at = self.last_run_at

        next_run_at: None | str | Unset
        if isinstance(self.next_run_at, Unset):
            next_run_at = UNSET
        elif isinstance(self.next_run_at, datetime.datetime):
            next_run_at = self.next_run_at.isoformat()
        else:
            next_run_at = self.next_run_at

        last_error: None | str | Unset
        if isinstance(self.last_error, Unset):
            last_error = UNSET
        else:
            last_error = self.last_error

        created_at: None | str | Unset
        if isinstance(self.created_at, Unset):
            created_at = UNSET
        elif isinstance(self.created_at, datetime.datetime):
            created_at = self.created_at.isoformat()
        else:
            created_at = self.created_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "scope": scope,
                "scope_id": scope_id,
                "format": format_,
                "period": period,
                "schedule": schedule,
                "send_hour": send_hour,
                "send_weekday": send_weekday,
                "email_recipients": email_recipients,
                "is_active": is_active,
            }
        )
        if scope_name is not UNSET:
            field_dict["scope_name"] = scope_name
        if scope_check_ids is not UNSET:
            field_dict["scope_check_ids"] = scope_check_ids
        if last_run_at is not UNSET:
            field_dict["last_run_at"] = last_run_at
        if next_run_at is not UNSET:
            field_dict["next_run_at"] = next_run_at
        if last_error is not UNSET:
            field_dict["last_error"] = last_error
        if created_at is not UNSET:
            field_dict["created_at"] = created_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        scope = d.pop("scope")

        scope_id = d.pop("scope_id")

        format_ = d.pop("format")

        period = d.pop("period")

        schedule = d.pop("schedule")

        send_hour = d.pop("send_hour")

        send_weekday = d.pop("send_weekday")

        email_recipients = d.pop("email_recipients")

        is_active = d.pop("is_active")

        def _parse_scope_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        scope_name = _parse_scope_name(d.pop("scope_name", UNSET))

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

        def _parse_last_run_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_run_at_type_0 = datetime.datetime.fromisoformat(data)

                return last_run_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_run_at = _parse_last_run_at(d.pop("last_run_at", UNSET))

        def _parse_next_run_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                next_run_at_type_0 = datetime.datetime.fromisoformat(data)

                return next_run_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        next_run_at = _parse_next_run_at(d.pop("next_run_at", UNSET))

        def _parse_last_error(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        last_error = _parse_last_error(d.pop("last_error", UNSET))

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

        scheduled_report_response = cls(
            id=id,
            name=name,
            scope=scope,
            scope_id=scope_id,
            format_=format_,
            period=period,
            schedule=schedule,
            send_hour=send_hour,
            send_weekday=send_weekday,
            email_recipients=email_recipients,
            is_active=is_active,
            scope_name=scope_name,
            scope_check_ids=scope_check_ids,
            last_run_at=last_run_at,
            next_run_at=next_run_at,
            last_error=last_error,
            created_at=created_at,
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
