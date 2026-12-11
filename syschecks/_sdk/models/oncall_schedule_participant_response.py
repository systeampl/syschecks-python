from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="OncallScheduleParticipantResponse")


@_attrs_define
class OncallScheduleParticipantResponse:
    """
    Attributes:
        id (int):
        position (int):
        end_time (None | str | Unset):
        invited_email (None | str | Unset):
        pending (bool | Unset):  Default: False.
        pending_membership_id (int | None | Unset):
        start_time (None | str | Unset):
        user_email (None | str | Unset):
        user_id (int | None | Unset):
        user_name (None | str | Unset):
        weekdays (list[int] | None | Unset):
    """

    id: int
    position: int
    end_time: None | str | Unset = UNSET
    invited_email: None | str | Unset = UNSET
    pending: bool | Unset = False
    pending_membership_id: int | None | Unset = UNSET
    start_time: None | str | Unset = UNSET
    user_email: None | str | Unset = UNSET
    user_id: int | None | Unset = UNSET
    user_name: None | str | Unset = UNSET
    weekdays: list[int] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        position = self.position

        end_time: None | str | Unset
        if isinstance(self.end_time, Unset):
            end_time = UNSET
        else:
            end_time = self.end_time

        invited_email: None | str | Unset
        if isinstance(self.invited_email, Unset):
            invited_email = UNSET
        else:
            invited_email = self.invited_email

        pending = self.pending

        pending_membership_id: int | None | Unset
        if isinstance(self.pending_membership_id, Unset):
            pending_membership_id = UNSET
        else:
            pending_membership_id = self.pending_membership_id

        start_time: None | str | Unset
        if isinstance(self.start_time, Unset):
            start_time = UNSET
        else:
            start_time = self.start_time

        user_email: None | str | Unset
        if isinstance(self.user_email, Unset):
            user_email = UNSET
        else:
            user_email = self.user_email

        user_id: int | None | Unset
        if isinstance(self.user_id, Unset):
            user_id = UNSET
        else:
            user_id = self.user_id

        user_name: None | str | Unset
        if isinstance(self.user_name, Unset):
            user_name = UNSET
        else:
            user_name = self.user_name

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
                "position": position,
            }
        )
        if end_time is not UNSET:
            field_dict["end_time"] = end_time
        if invited_email is not UNSET:
            field_dict["invited_email"] = invited_email
        if pending is not UNSET:
            field_dict["pending"] = pending
        if pending_membership_id is not UNSET:
            field_dict["pending_membership_id"] = pending_membership_id
        if start_time is not UNSET:
            field_dict["start_time"] = start_time
        if user_email is not UNSET:
            field_dict["user_email"] = user_email
        if user_id is not UNSET:
            field_dict["user_id"] = user_id
        if user_name is not UNSET:
            field_dict["user_name"] = user_name
        if weekdays is not UNSET:
            field_dict["weekdays"] = weekdays

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        position = d.pop("position")

        def _parse_end_time(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        end_time = _parse_end_time(d.pop("end_time", UNSET))

        def _parse_invited_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invited_email = _parse_invited_email(d.pop("invited_email", UNSET))

        pending = d.pop("pending", UNSET)

        def _parse_pending_membership_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        pending_membership_id = _parse_pending_membership_id(
            d.pop("pending_membership_id", UNSET)
        )

        def _parse_start_time(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        start_time = _parse_start_time(d.pop("start_time", UNSET))

        def _parse_user_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        user_email = _parse_user_email(d.pop("user_email", UNSET))

        def _parse_user_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        user_id = _parse_user_id(d.pop("user_id", UNSET))

        def _parse_user_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        user_name = _parse_user_name(d.pop("user_name", UNSET))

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

        oncall_schedule_participant_response = cls(
            id=id,
            position=position,
            end_time=end_time,
            invited_email=invited_email,
            pending=pending,
            pending_membership_id=pending_membership_id,
            start_time=start_time,
            user_email=user_email,
            user_id=user_id,
            user_name=user_name,
            weekdays=weekdays,
        )

        oncall_schedule_participant_response.additional_properties = d
        return oncall_schedule_participant_response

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
