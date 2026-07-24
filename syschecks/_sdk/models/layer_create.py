from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.participant_schema import ParticipantSchema


T = TypeVar("T", bound="LayerCreate")


@_attrs_define
class LayerCreate:
    """
    Attributes:
        name (str):
        priority (int | Unset):  Default: 0.
        rotation_type (str | Unset):  Default: 'WEEKLY'.
        timezone (str | Unset):  Default: 'UTC'.
        start_time (None | str | Unset):
        end_time (None | str | Unset):
        weekdays (list[int] | None | Unset):
        participants (list[ParticipantSchema] | Unset):
    """

    name: str
    priority: int | Unset = 0
    rotation_type: str | Unset = "WEEKLY"
    timezone: str | Unset = "UTC"
    start_time: None | str | Unset = UNSET
    end_time: None | str | Unset = UNSET
    weekdays: list[int] | None | Unset = UNSET
    participants: list[ParticipantSchema] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        priority = self.priority

        rotation_type = self.rotation_type

        timezone = self.timezone

        start_time: None | str | Unset
        if isinstance(self.start_time, Unset):
            start_time = UNSET
        else:
            start_time = self.start_time

        end_time: None | str | Unset
        if isinstance(self.end_time, Unset):
            end_time = UNSET
        else:
            end_time = self.end_time

        weekdays: list[int] | None | Unset
        if isinstance(self.weekdays, Unset):
            weekdays = UNSET
        elif isinstance(self.weekdays, list):
            weekdays = self.weekdays

        else:
            weekdays = self.weekdays

        participants: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.participants, Unset):
            participants = []
            for participants_item_data in self.participants:
                participants_item = participants_item_data.to_dict()
                participants.append(participants_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
            }
        )
        if priority is not UNSET:
            field_dict["priority"] = priority
        if rotation_type is not UNSET:
            field_dict["rotation_type"] = rotation_type
        if timezone is not UNSET:
            field_dict["timezone"] = timezone
        if start_time is not UNSET:
            field_dict["start_time"] = start_time
        if end_time is not UNSET:
            field_dict["end_time"] = end_time
        if weekdays is not UNSET:
            field_dict["weekdays"] = weekdays
        if participants is not UNSET:
            field_dict["participants"] = participants

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.participant_schema import ParticipantSchema

        d = dict(src_dict)
        name = d.pop("name")

        priority = d.pop("priority", UNSET)

        rotation_type = d.pop("rotation_type", UNSET)

        timezone = d.pop("timezone", UNSET)

        def _parse_start_time(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        start_time = _parse_start_time(d.pop("start_time", UNSET))

        def _parse_end_time(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        end_time = _parse_end_time(d.pop("end_time", UNSET))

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

        _participants = d.pop("participants", UNSET)
        participants: list[ParticipantSchema] | Unset = UNSET
        if _participants is not UNSET:
            participants = []
            for participants_item_data in _participants:
                participants_item = ParticipantSchema.from_dict(participants_item_data)

                participants.append(participants_item)

        layer_create = cls(
            name=name,
            priority=priority,
            rotation_type=rotation_type,
            timezone=timezone,
            start_time=start_time,
            end_time=end_time,
            weekdays=weekdays,
            participants=participants,
        )

        layer_create.additional_properties = d
        return layer_create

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
