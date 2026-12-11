from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.oncall_schedule_layer_participant_response import (
        OncallScheduleLayerParticipantResponse,
    )


T = TypeVar("T", bound="OncallScheduleLayerResponse")


@_attrs_define
class OncallScheduleLayerResponse:
    """
    Attributes:
        id (int):
        is_active (bool):
        name (str):
        priority (int):
        rotation_type (str):
        timezone (str):
        end_time (None | str | Unset):
        participants (list[OncallScheduleLayerParticipantResponse] | Unset):
        rotation_end (None | str | Unset):
        rotation_length (int | None | Unset):
        rotation_start (None | str | Unset):
        rotation_unit (None | str | Unset):
        start_time (None | str | Unset):
        weekdays (list[int] | None | Unset):
    """

    id: int
    is_active: bool
    name: str
    priority: int
    rotation_type: str
    timezone: str
    end_time: None | str | Unset = UNSET
    participants: list[OncallScheduleLayerParticipantResponse] | Unset = UNSET
    rotation_end: None | str | Unset = UNSET
    rotation_length: int | None | Unset = UNSET
    rotation_start: None | str | Unset = UNSET
    rotation_unit: None | str | Unset = UNSET
    start_time: None | str | Unset = UNSET
    weekdays: list[int] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        is_active = self.is_active

        name = self.name

        priority = self.priority

        rotation_type = self.rotation_type

        timezone = self.timezone

        end_time: None | str | Unset
        if isinstance(self.end_time, Unset):
            end_time = UNSET
        else:
            end_time = self.end_time

        participants: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.participants, Unset):
            participants = []
            for participants_item_data in self.participants:
                participants_item = participants_item_data.to_dict()
                participants.append(participants_item)

        rotation_end: None | str | Unset
        if isinstance(self.rotation_end, Unset):
            rotation_end = UNSET
        else:
            rotation_end = self.rotation_end

        rotation_length: int | None | Unset
        if isinstance(self.rotation_length, Unset):
            rotation_length = UNSET
        else:
            rotation_length = self.rotation_length

        rotation_start: None | str | Unset
        if isinstance(self.rotation_start, Unset):
            rotation_start = UNSET
        else:
            rotation_start = self.rotation_start

        rotation_unit: None | str | Unset
        if isinstance(self.rotation_unit, Unset):
            rotation_unit = UNSET
        else:
            rotation_unit = self.rotation_unit

        start_time: None | str | Unset
        if isinstance(self.start_time, Unset):
            start_time = UNSET
        else:
            start_time = self.start_time

        weekdays: list[int] | None | Unset
        if isinstance(self.weekdays, Unset):
            weekdays = UNSET
        elif isinstance(self.weekdays, list):
            weekdays = self.weekdays

        else:
            weekdays = self.weekdays

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "is_active": is_active,
                "name": name,
                "priority": priority,
                "rotation_type": rotation_type,
                "timezone": timezone,
            }
        )
        if end_time is not UNSET:
            field_dict["end_time"] = end_time
        if participants is not UNSET:
            field_dict["participants"] = participants
        if rotation_end is not UNSET:
            field_dict["rotation_end"] = rotation_end
        if rotation_length is not UNSET:
            field_dict["rotation_length"] = rotation_length
        if rotation_start is not UNSET:
            field_dict["rotation_start"] = rotation_start
        if rotation_unit is not UNSET:
            field_dict["rotation_unit"] = rotation_unit
        if start_time is not UNSET:
            field_dict["start_time"] = start_time
        if weekdays is not UNSET:
            field_dict["weekdays"] = weekdays

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.oncall_schedule_layer_participant_response import (
            OncallScheduleLayerParticipantResponse,
        )

        d = dict(src_dict)
        id = d.pop("id")

        is_active = d.pop("is_active")

        name = d.pop("name")

        priority = d.pop("priority")

        rotation_type = d.pop("rotation_type")

        timezone = d.pop("timezone")

        def _parse_end_time(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        end_time = _parse_end_time(d.pop("end_time", UNSET))

        _participants = d.pop("participants", UNSET)
        participants: list[OncallScheduleLayerParticipantResponse] | Unset = UNSET
        if _participants is not UNSET:
            participants = []
            for participants_item_data in _participants:
                participants_item = OncallScheduleLayerParticipantResponse.from_dict(
                    participants_item_data
                )

                participants.append(participants_item)

        def _parse_rotation_end(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        rotation_end = _parse_rotation_end(d.pop("rotation_end", UNSET))

        def _parse_rotation_length(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        rotation_length = _parse_rotation_length(d.pop("rotation_length", UNSET))

        def _parse_rotation_start(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        rotation_start = _parse_rotation_start(d.pop("rotation_start", UNSET))

        def _parse_rotation_unit(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        rotation_unit = _parse_rotation_unit(d.pop("rotation_unit", UNSET))

        def _parse_start_time(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        start_time = _parse_start_time(d.pop("start_time", UNSET))

        def _parse_weekdays(data: object) -> list[int] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                weekdays_type_0 = cast(list[int], data)

                return weekdays_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int] | None | Unset, data)

        weekdays = _parse_weekdays(d.pop("weekdays", UNSET))

        oncall_schedule_layer_response = cls(
            id=id,
            is_active=is_active,
            name=name,
            priority=priority,
            rotation_type=rotation_type,
            timezone=timezone,
            end_time=end_time,
            participants=participants,
            rotation_end=rotation_end,
            rotation_length=rotation_length,
            rotation_start=rotation_start,
            rotation_unit=rotation_unit,
            start_time=start_time,
            weekdays=weekdays,
        )

        oncall_schedule_layer_response.additional_properties = d
        return oncall_schedule_layer_response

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
