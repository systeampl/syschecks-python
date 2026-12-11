from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="ParticipantSchema")


@_attrs_define
class ParticipantSchema:
    """
    Attributes:
        end_time (None | str | Unset):
        pending_membership_id (int | None | Unset):
        position (int | Unset):  Default: 0.
        start_time (None | str | Unset):
        user_id (int | None | Unset):
        weekdays (list[int] | None | Unset):
    """

    end_time: None | str | Unset = UNSET
    pending_membership_id: int | None | Unset = UNSET
    position: int | Unset = 0
    start_time: None | str | Unset = UNSET
    user_id: int | None | Unset = UNSET
    weekdays: list[int] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        end_time: None | str | Unset
        if isinstance(self.end_time, Unset):
            end_time = UNSET
        else:
            end_time = self.end_time

        pending_membership_id: int | None | Unset
        if isinstance(self.pending_membership_id, Unset):
            pending_membership_id = UNSET
        else:
            pending_membership_id = self.pending_membership_id

        position = self.position

        start_time: None | str | Unset
        if isinstance(self.start_time, Unset):
            start_time = UNSET
        else:
            start_time = self.start_time

        user_id: int | None | Unset
        if isinstance(self.user_id, Unset):
            user_id = UNSET
        else:
            user_id = self.user_id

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
        if pending_membership_id is not UNSET:
            field_dict["pending_membership_id"] = pending_membership_id
        if position is not UNSET:
            field_dict["position"] = position
        if start_time is not UNSET:
            field_dict["start_time"] = start_time
        if user_id is not UNSET:
            field_dict["user_id"] = user_id
        if weekdays is not UNSET:
            field_dict["weekdays"] = weekdays

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_end_time(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        end_time = _parse_end_time(d.pop("end_time", UNSET))

        def _parse_pending_membership_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        pending_membership_id = _parse_pending_membership_id(
            d.pop("pending_membership_id", UNSET)
        )

        position = d.pop("position", UNSET)

        def _parse_start_time(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        start_time = _parse_start_time(d.pop("start_time", UNSET))

        def _parse_user_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        user_id = _parse_user_id(d.pop("user_id", UNSET))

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

        participant_schema = cls(
            end_time=end_time,
            pending_membership_id=pending_membership_id,
            position=position,
            start_time=start_time,
            user_id=user_id,
            weekdays=weekdays,
        )

        participant_schema.additional_properties = d
        return participant_schema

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
