from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.participant_schema import ParticipantSchema


T = TypeVar("T", bound="ScheduleCreate")


@_attrs_define
class ScheduleCreate:
    """
    Attributes:
        name (str):
        participants (list[ParticipantSchema] | Unset):
        rotation_end (None | str | Unset):
        rotation_length (int | None | Unset):
        rotation_start (None | str | Unset):
        rotation_type (str | Unset):  Default: 'WEEKLY'.
        rotation_unit (None | str | Unset):
        timezone (str | Unset):  Default: 'UTC'.
    """

    name: str
    participants: list[ParticipantSchema] | Unset = UNSET
    rotation_end: None | str | Unset = UNSET
    rotation_length: int | None | Unset = UNSET
    rotation_start: None | str | Unset = UNSET
    rotation_type: str | Unset = "WEEKLY"
    rotation_unit: None | str | Unset = UNSET
    timezone: str | Unset = "UTC"
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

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

        rotation_type = self.rotation_type

        rotation_unit: None | str | Unset
        if isinstance(self.rotation_unit, Unset):
            rotation_unit = UNSET
        else:
            rotation_unit = self.rotation_unit

        timezone = self.timezone

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
            }
        )
        if participants is not UNSET:
            field_dict["participants"] = participants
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
        if timezone is not UNSET:
            field_dict["timezone"] = timezone

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.participant_schema import ParticipantSchema

        d = dict(src_dict)
        name = d.pop("name")

        _participants = d.pop("participants", UNSET)
        participants: list[ParticipantSchema] | Unset = UNSET
        if _participants is not UNSET:
            participants = []
            for participants_item_data in _participants:
                participants_item = ParticipantSchema.from_dict(participants_item_data)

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

        rotation_type = d.pop("rotation_type", UNSET)

        def _parse_rotation_unit(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        rotation_unit = _parse_rotation_unit(d.pop("rotation_unit", UNSET))

        timezone = d.pop("timezone", UNSET)

        schedule_create = cls(
            name=name,
            participants=participants,
            rotation_end=rotation_end,
            rotation_length=rotation_length,
            rotation_start=rotation_start,
            rotation_type=rotation_type,
            rotation_unit=rotation_unit,
            timezone=timezone,
        )

        schedule_create.additional_properties = d
        return schedule_create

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
