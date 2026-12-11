from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.maintenance_window_create_recurrence_pattern_type_0 import (
        MaintenanceWindowCreateRecurrencePatternType0,
    )


T = TypeVar("T", bound="MaintenanceWindowCreate")


@_attrs_define
class MaintenanceWindowCreate:
    """
    Attributes:
        end_time (str):
        name (str):
        start_time (str):
        check_ids (list[int] | None | Unset):
        description (None | str | Unset):
        is_recurring (bool | Unset):  Default: False.
        notify_before_minutes (int | None | Unset):
        organization_id (int | None | Unset):
        project_ids (list[int] | None | Unset):
        recurrence_pattern (MaintenanceWindowCreateRecurrencePatternType0 | None | Unset):
        show_on_status_page (bool | Unset):  Default: False.
        timezone (str | Unset):  Default: 'UTC'.
    """

    end_time: str
    name: str
    start_time: str
    check_ids: list[int] | None | Unset = UNSET
    description: None | str | Unset = UNSET
    is_recurring: bool | Unset = False
    notify_before_minutes: int | None | Unset = UNSET
    organization_id: int | None | Unset = UNSET
    project_ids: list[int] | None | Unset = UNSET
    recurrence_pattern: MaintenanceWindowCreateRecurrencePatternType0 | None | Unset = (
        UNSET
    )
    show_on_status_page: bool | Unset = False
    timezone: str | Unset = "UTC"
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.maintenance_window_create_recurrence_pattern_type_0 import (
            MaintenanceWindowCreateRecurrencePatternType0,
        )

        end_time = self.end_time

        name = self.name

        start_time = self.start_time

        check_ids: list[int] | None | Unset
        if isinstance(self.check_ids, Unset):
            check_ids = UNSET
        elif isinstance(self.check_ids, list):
            check_ids = self.check_ids

        else:
            check_ids = self.check_ids

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        is_recurring = self.is_recurring

        notify_before_minutes: int | None | Unset
        if isinstance(self.notify_before_minutes, Unset):
            notify_before_minutes = UNSET
        else:
            notify_before_minutes = self.notify_before_minutes

        organization_id: int | None | Unset
        if isinstance(self.organization_id, Unset):
            organization_id = UNSET
        else:
            organization_id = self.organization_id

        project_ids: list[int] | None | Unset
        if isinstance(self.project_ids, Unset):
            project_ids = UNSET
        elif isinstance(self.project_ids, list):
            project_ids = self.project_ids

        else:
            project_ids = self.project_ids

        recurrence_pattern: dict[str, Any] | None | Unset
        if isinstance(self.recurrence_pattern, Unset):
            recurrence_pattern = UNSET
        elif isinstance(
            self.recurrence_pattern, MaintenanceWindowCreateRecurrencePatternType0
        ):
            recurrence_pattern = self.recurrence_pattern.to_dict()
        else:
            recurrence_pattern = self.recurrence_pattern

        show_on_status_page = self.show_on_status_page

        timezone = self.timezone

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "end_time": end_time,
                "name": name,
                "start_time": start_time,
            }
        )
        if check_ids is not UNSET:
            field_dict["check_ids"] = check_ids
        if description is not UNSET:
            field_dict["description"] = description
        if is_recurring is not UNSET:
            field_dict["is_recurring"] = is_recurring
        if notify_before_minutes is not UNSET:
            field_dict["notify_before_minutes"] = notify_before_minutes
        if organization_id is not UNSET:
            field_dict["organization_id"] = organization_id
        if project_ids is not UNSET:
            field_dict["project_ids"] = project_ids
        if recurrence_pattern is not UNSET:
            field_dict["recurrence_pattern"] = recurrence_pattern
        if show_on_status_page is not UNSET:
            field_dict["show_on_status_page"] = show_on_status_page
        if timezone is not UNSET:
            field_dict["timezone"] = timezone

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.maintenance_window_create_recurrence_pattern_type_0 import (
            MaintenanceWindowCreateRecurrencePatternType0,
        )

        d = dict(src_dict)
        end_time = d.pop("end_time")

        name = d.pop("name")

        start_time = d.pop("start_time")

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

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        is_recurring = d.pop("is_recurring", UNSET)

        def _parse_notify_before_minutes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        notify_before_minutes = _parse_notify_before_minutes(
            d.pop("notify_before_minutes", UNSET)
        )

        def _parse_organization_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        organization_id = _parse_organization_id(d.pop("organization_id", UNSET))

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

        def _parse_recurrence_pattern(
            data: object,
        ) -> MaintenanceWindowCreateRecurrencePatternType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                recurrence_pattern_type_0 = (
                    MaintenanceWindowCreateRecurrencePatternType0.from_dict(data)
                )

                return recurrence_pattern_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                MaintenanceWindowCreateRecurrencePatternType0 | None | Unset, data
            )

        recurrence_pattern = _parse_recurrence_pattern(
            d.pop("recurrence_pattern", UNSET)
        )

        show_on_status_page = d.pop("show_on_status_page", UNSET)

        timezone = d.pop("timezone", UNSET)

        maintenance_window_create = cls(
            end_time=end_time,
            name=name,
            start_time=start_time,
            check_ids=check_ids,
            description=description,
            is_recurring=is_recurring,
            notify_before_minutes=notify_before_minutes,
            organization_id=organization_id,
            project_ids=project_ids,
            recurrence_pattern=recurrence_pattern,
            show_on_status_page=show_on_status_page,
            timezone=timezone,
        )

        maintenance_window_create.additional_properties = d
        return maintenance_window_create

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
