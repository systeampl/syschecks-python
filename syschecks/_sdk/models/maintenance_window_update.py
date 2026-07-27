from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.maintenance_window_update_recurrence_pattern_type_0 import (
        MaintenanceWindowUpdateRecurrencePatternType0,
    )


T = TypeVar("T", bound="MaintenanceWindowUpdate")


@_attrs_define
class MaintenanceWindowUpdate:
    """
    Attributes:
        name (None | str | Unset):
        description (None | str | Unset):
        start_time (datetime.datetime | None | Unset):
        end_time (datetime.datetime | None | Unset):
        timezone (None | str | Unset):
        check_ids (list[int] | None | Unset):
        project_ids (list[int] | None | Unset):
        is_recurring (bool | None | Unset):
        recurrence_pattern (MaintenanceWindowUpdateRecurrencePatternType0 | None | Unset):
        is_active (bool | None | Unset):
        notify_before_minutes (int | None | Unset):
    """

    name: None | str | Unset = UNSET
    description: None | str | Unset = UNSET
    start_time: datetime.datetime | None | Unset = UNSET
    end_time: datetime.datetime | None | Unset = UNSET
    timezone: None | str | Unset = UNSET
    check_ids: list[int] | None | Unset = UNSET
    project_ids: list[int] | None | Unset = UNSET
    is_recurring: bool | None | Unset = UNSET
    recurrence_pattern: MaintenanceWindowUpdateRecurrencePatternType0 | None | Unset = (
        UNSET
    )
    is_active: bool | None | Unset = UNSET
    notify_before_minutes: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.maintenance_window_update_recurrence_pattern_type_0 import (
            MaintenanceWindowUpdateRecurrencePatternType0,
        )

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        start_time: None | str | Unset
        if isinstance(self.start_time, Unset):
            start_time = UNSET
        elif isinstance(self.start_time, datetime.datetime):
            start_time = self.start_time.isoformat()
        else:
            start_time = self.start_time

        end_time: None | str | Unset
        if isinstance(self.end_time, Unset):
            end_time = UNSET
        elif isinstance(self.end_time, datetime.datetime):
            end_time = self.end_time.isoformat()
        else:
            end_time = self.end_time

        timezone: None | str | Unset
        if isinstance(self.timezone, Unset):
            timezone = UNSET
        else:
            timezone = self.timezone

        check_ids: list[int] | None | Unset
        if isinstance(self.check_ids, Unset):
            check_ids = UNSET
        elif isinstance(self.check_ids, list):
            check_ids = self.check_ids

        else:
            check_ids = self.check_ids

        project_ids: list[int] | None | Unset
        if isinstance(self.project_ids, Unset):
            project_ids = UNSET
        elif isinstance(self.project_ids, list):
            project_ids = self.project_ids

        else:
            project_ids = self.project_ids

        is_recurring: bool | None | Unset
        if isinstance(self.is_recurring, Unset):
            is_recurring = UNSET
        else:
            is_recurring = self.is_recurring

        recurrence_pattern: dict[str, Any] | None | Unset
        if isinstance(self.recurrence_pattern, Unset):
            recurrence_pattern = UNSET
        elif isinstance(
            self.recurrence_pattern, MaintenanceWindowUpdateRecurrencePatternType0
        ):
            recurrence_pattern = self.recurrence_pattern.to_dict()
        else:
            recurrence_pattern = self.recurrence_pattern

        is_active: bool | None | Unset
        if isinstance(self.is_active, Unset):
            is_active = UNSET
        else:
            is_active = self.is_active

        notify_before_minutes: int | None | Unset
        if isinstance(self.notify_before_minutes, Unset):
            notify_before_minutes = UNSET
        else:
            notify_before_minutes = self.notify_before_minutes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if start_time is not UNSET:
            field_dict["start_time"] = start_time
        if end_time is not UNSET:
            field_dict["end_time"] = end_time
        if timezone is not UNSET:
            field_dict["timezone"] = timezone
        if check_ids is not UNSET:
            field_dict["check_ids"] = check_ids
        if project_ids is not UNSET:
            field_dict["project_ids"] = project_ids
        if is_recurring is not UNSET:
            field_dict["is_recurring"] = is_recurring
        if recurrence_pattern is not UNSET:
            field_dict["recurrence_pattern"] = recurrence_pattern
        if is_active is not UNSET:
            field_dict["is_active"] = is_active
        if notify_before_minutes is not UNSET:
            field_dict["notify_before_minutes"] = notify_before_minutes

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.maintenance_window_update_recurrence_pattern_type_0 import (
            MaintenanceWindowUpdateRecurrencePatternType0,
        )

        d = dict(src_dict)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_start_time(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                start_time_type_0 = datetime.datetime.fromisoformat(data)

                return start_time_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        start_time = _parse_start_time(d.pop("start_time", UNSET))

        def _parse_end_time(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                end_time_type_0 = datetime.datetime.fromisoformat(data)

                return end_time_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        end_time = _parse_end_time(d.pop("end_time", UNSET))

        def _parse_timezone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        timezone = _parse_timezone(d.pop("timezone", UNSET))

        def _parse_check_ids(data: object) -> list[int] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                check_ids_type_0 = cast(list[int], data)

                return check_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int] | None | Unset, data)

        check_ids = _parse_check_ids(d.pop("check_ids", UNSET))

        def _parse_project_ids(data: object) -> list[int] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                project_ids_type_0 = cast(list[int], data)

                return project_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int] | None | Unset, data)

        project_ids = _parse_project_ids(d.pop("project_ids", UNSET))

        def _parse_is_recurring(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_recurring = _parse_is_recurring(d.pop("is_recurring", UNSET))

        def _parse_recurrence_pattern(
            data: object,
        ) -> MaintenanceWindowUpdateRecurrencePatternType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                recurrence_pattern_type_0 = (
                    MaintenanceWindowUpdateRecurrencePatternType0.from_dict(data)
                )

                return recurrence_pattern_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                MaintenanceWindowUpdateRecurrencePatternType0 | None | Unset, data
            )

        recurrence_pattern = _parse_recurrence_pattern(
            d.pop("recurrence_pattern", UNSET)
        )

        def _parse_is_active(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_active = _parse_is_active(d.pop("is_active", UNSET))

        def _parse_notify_before_minutes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        notify_before_minutes = _parse_notify_before_minutes(
            d.pop("notify_before_minutes", UNSET)
        )

        maintenance_window_update = cls(
            name=name,
            description=description,
            start_time=start_time,
            end_time=end_time,
            timezone=timezone,
            check_ids=check_ids,
            project_ids=project_ids,
            is_recurring=is_recurring,
            recurrence_pattern=recurrence_pattern,
            is_active=is_active,
            notify_before_minutes=notify_before_minutes,
        )

        maintenance_window_update.additional_properties = d
        return maintenance_window_update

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
