from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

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
        timezone (str | Unset):  Default: 'UTC'.
        rotation_type (str | Unset):  Default: 'WEEKLY'.
        participants (list[ParticipantSchema] | Unset):
    """

    name: str
    timezone: str | Unset = "UTC"
    rotation_type: str | Unset = "WEEKLY"
    participants: list[ParticipantSchema] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        timezone = self.timezone

        rotation_type = self.rotation_type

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
        if timezone is not UNSET:
            field_dict["timezone"] = timezone
        if rotation_type is not UNSET:
            field_dict["rotation_type"] = rotation_type
        if participants is not UNSET:
            field_dict["participants"] = participants

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.participant_schema import ParticipantSchema

        d = dict(src_dict)
        name = d.pop("name")

        timezone = d.pop("timezone", UNSET)

        rotation_type = d.pop("rotation_type", UNSET)

        _participants = d.pop("participants", UNSET)
        participants: list[ParticipantSchema] | Unset = UNSET
        if _participants is not UNSET:
            participants = []
            for participants_item_data in _participants:
                participants_item = ParticipantSchema.from_dict(participants_item_data)

                participants.append(participants_item)

        schedule_create = cls(
            name=name,
            timezone=timezone,
            rotation_type=rotation_type,
            participants=participants,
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
