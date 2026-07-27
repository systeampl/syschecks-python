from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.maintenance_window_response_recurrence_pattern_type_0 import (
        MaintenanceWindowResponseRecurrencePatternType0,
    )


T = TypeVar("T", bound="MaintenanceWindowResponse")


@_attrs_define
class MaintenanceWindowResponse:
    """
    Attributes:
        name (str):
        start_time (datetime.datetime):
        end_time (datetime.datetime):
        id (int):
        is_active (bool):
        user_id (int):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        description (None | str | Unset):
        timezone (str | Unset):  Default: 'UTC'.
        organization_id (int | None | Unset):
        check_ids (list[int] | None | Unset):
        project_ids (list[int] | None | Unset):
        is_recurring (bool | Unset):  Default: False.
        recurrence_pattern (MaintenanceWindowResponseRecurrencePatternType0 | None | Unset):
        notify_before_minutes (int | None | Unset):
    """

    name: str
    start_time: datetime.datetime
    end_time: datetime.datetime
    id: int
    is_active: bool
    user_id: int
    created_at: datetime.datetime
    updated_at: datetime.datetime
    description: None | str | Unset = UNSET
    timezone: str | Unset = "UTC"
    organization_id: int | None | Unset = UNSET
    check_ids: list[int] | None | Unset = UNSET
    project_ids: list[int] | None | Unset = UNSET
    is_recurring: bool | Unset = False
    recurrence_pattern: (
        MaintenanceWindowResponseRecurrencePatternType0 | None | Unset
    ) = UNSET
    notify_before_minutes: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.maintenance_window_response_recurrence_pattern_type_0 import (
            MaintenanceWindowResponseRecurrencePatternType0,
        )

        name = self.name

        start_time = self.start_time.isoformat()

        end_time = self.end_time.isoformat()

        id = self.id

        is_active = self.is_active

        user_id = self.user_id

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        timezone = self.timezone

        organization_id: int | None | Unset
        if isinstance(self.organization_id, Unset):
            organization_id = UNSET
        else:
            organization_id = self.organization_id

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

        is_recurring = self.is_recurring

        recurrence_pattern: dict[str, Any] | None | Unset
        if isinstance(self.recurrence_pattern, Unset):
            recurrence_pattern = UNSET
        elif isinstance(
            self.recurrence_pattern, MaintenanceWindowResponseRecurrencePatternType0
        ):
            recurrence_pattern = self.recurrence_pattern.to_dict()
        else:
            recurrence_pattern = self.recurrence_pattern

        notify_before_minutes: int | None | Unset
        if isinstance(self.notify_before_minutes, Unset):
            notify_before_minutes = UNSET
        else:
            notify_before_minutes = self.notify_before_minutes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "start_time": start_time,
                "end_time": end_time,
                "id": id,
                "is_active": is_active,
                "user_id": user_id,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if timezone is not UNSET:
            field_dict["timezone"] = timezone
        if organization_id is not UNSET:
            field_dict["organization_id"] = organization_id
        if check_ids is not UNSET:
            field_dict["check_ids"] = check_ids
        if project_ids is not UNSET:
            field_dict["project_ids"] = project_ids
        if is_recurring is not UNSET:
            field_dict["is_recurring"] = is_recurring
        if recurrence_pattern is not UNSET:
            field_dict["recurrence_pattern"] = recurrence_pattern
        if notify_before_minutes is not UNSET:
            field_dict["notify_before_minutes"] = notify_before_minutes

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.maintenance_window_response_recurrence_pattern_type_0 import (
            MaintenanceWindowResponseRecurrencePatternType0,
        )

        d = dict(src_dict)
        name = d.pop("name")

        start_time = datetime.datetime.fromisoformat(d.pop("start_time"))

        end_time = datetime.datetime.fromisoformat(d.pop("end_time"))

        id = d.pop("id")

        is_active = d.pop("is_active")

        user_id = d.pop("user_id")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        timezone = d.pop("timezone", UNSET)

        def _parse_organization_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        organization_id = _parse_organization_id(d.pop("organization_id", UNSET))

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

        is_recurring = d.pop("is_recurring", UNSET)

        def _parse_recurrence_pattern(
            data: object,
        ) -> MaintenanceWindowResponseRecurrencePatternType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                recurrence_pattern_type_0 = (
                    MaintenanceWindowResponseRecurrencePatternType0.from_dict(data)
                )

                return recurrence_pattern_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                MaintenanceWindowResponseRecurrencePatternType0 | None | Unset, data
            )

        recurrence_pattern = _parse_recurrence_pattern(
            d.pop("recurrence_pattern", UNSET)
        )

        def _parse_notify_before_minutes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        notify_before_minutes = _parse_notify_before_minutes(
            d.pop("notify_before_minutes", UNSET)
        )

        maintenance_window_response = cls(
            name=name,
            start_time=start_time,
            end_time=end_time,
            id=id,
            is_active=is_active,
            user_id=user_id,
            created_at=created_at,
            updated_at=updated_at,
            description=description,
            timezone=timezone,
            organization_id=organization_id,
            check_ids=check_ids,
            project_ids=project_ids,
            is_recurring=is_recurring,
            recurrence_pattern=recurrence_pattern,
            notify_before_minutes=notify_before_minutes,
        )

        maintenance_window_response.additional_properties = d
        return maintenance_window_response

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
