from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.participant_schema import ParticipantSchema


T = TypeVar("T", bound="LayerUpdate")


@_attrs_define
class LayerUpdate:
    """
    Attributes:
        end_time (None | str | Unset):
        is_active (bool | None | Unset):
        name (None | str | Unset):
        participants (list[ParticipantSchema] | None | Unset):
        priority (int | None | Unset):
        rotation_end (None | str | Unset):
        rotation_length (int | None | Unset):
        rotation_start (None | str | Unset):
        rotation_type (None | str | Unset):
        rotation_unit (None | str | Unset):
        start_time (None | str | Unset):
        timezone (None | str | Unset):
        weekdays (list[int] | None | Unset):
    """

    end_time: None | str | Unset = UNSET
    is_active: bool | None | Unset = UNSET
    name: None | str | Unset = UNSET
    participants: list[ParticipantSchema] | None | Unset = UNSET
    priority: int | None | Unset = UNSET
    rotation_end: None | str | Unset = UNSET
    rotation_length: int | None | Unset = UNSET
    rotation_start: None | str | Unset = UNSET
    rotation_type: None | str | Unset = UNSET
    rotation_unit: None | str | Unset = UNSET
    start_time: None | str | Unset = UNSET
    timezone: None | str | Unset = UNSET
    weekdays: list[int] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        end_time: None | str | Unset
        if isinstance(self.end_time, Unset):
            end_time = UNSET
        else:
            end_time = self.end_time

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

        participants: list[dict[str, Any]] | None | Unset
        if isinstance(self.participants, Unset):
            participants = UNSET
        elif isinstance(self.participants, list):
            participants = []
            for participants_type_0_item_data in self.participants:
                participants_type_0_item = participants_type_0_item_data.to_dict()
                participants.append(participants_type_0_item)

        else:
            participants = self.participants

        priority: int | None | Unset
        if isinstance(self.priority, Unset):
            priority = UNSET
        else:
            priority = self.priority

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

        rotation_type: None | str | Unset
        if isinstance(self.rotation_type, Unset):
            rotation_type = UNSET
        else:
            rotation_type = self.rotation_type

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

        timezone: None | str | Unset
        if isinstance(self.timezone, Unset):
            timezone = UNSET
        else:
            timezone = self.timezone

        weekdays: list[int] | None | Unset
        if isinstance(self.weekdays, Unset):
            weekdays = UNSET
        elif isinstance(self.weekdays, list):
            weekdays = self.weekdays

        else:
            weekdays = self.weekdays

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if end_time is not UNSET:
            field_dict["end_time"] = end_time
        if is_active is not UNSET:
            field_dict["is_active"] = is_active
        if name is not UNSET:
            field_dict["name"] = name
        if participants is not UNSET:
            field_dict["participants"] = participants
        if priority is not UNSET:
            field_dict["priority"] = priority
        if rotation_end is not UNSET:
            field_dict["rotation_end"] = rotation_end
        if rotation_length is not UNSET:
            field_dict["rotation_length"] = rotation_length
        if rotation_start is not UNSET:
            field_dict["rotation_start"] = rotation_start
        if rotation_type is not UNSET:
            field_dict["rotation_type"] = rotation_type
        if rotation_unit is not UNSET:
            field_dict["rotation_unit"] = rotation_unit
        if start_time is not UNSET:
            field_dict["start_time"] = start_time
        if timezone is not UNSET:
            field_dict["timezone"] = timezone
        if weekdays is not UNSET:
            field_dict["weekdays"] = weekdays

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.participant_schema import ParticipantSchema

        d = dict(src_dict)

        def _parse_end_time(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        end_time = _parse_end_time(d.pop("end_time", UNSET))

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

        def _parse_participants(data: object) -> list[ParticipantSchema] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                participants_type_0 = []
                _participants_type_0 = data
                for participants_type_0_item_data in _participants_type_0:
                    participants_type_0_item = ParticipantSchema.from_dict(
                        participants_type_0_item_data
                    )

                    participants_type_0.append(participants_type_0_item)

                return participants_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ParticipantSchema] | None | Unset, data)

        participants = _parse_participants(d.pop("participants", UNSET))

        def _parse_priority(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        priority = _parse_priority(d.pop("priority", UNSET))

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

        def _parse_rotation_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        rotation_type = _parse_rotation_type(d.pop("rotation_type", UNSET))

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

        def _parse_timezone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        timezone = _parse_timezone(d.pop("timezone", UNSET))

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

        layer_update = cls(
            end_time=end_time,
            is_active=is_active,
            name=name,
            participants=participants,
            priority=priority,
            rotation_end=rotation_end,
            rotation_length=rotation_length,
            rotation_start=rotation_start,
            rotation_type=rotation_type,
            rotation_unit=rotation_unit,
            start_time=start_time,
            timezone=timezone,
            weekdays=weekdays,
        )

        layer_update.additional_properties = d
        return layer_update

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
