from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="OncallScheduleLayerParticipantResponse")


@_attrs_define
class OncallScheduleLayerParticipantResponse:
    """
    Attributes:
        id (int):
        position (int):
        invited_email (None | str | Unset):
        pending (bool | Unset):  Default: False.
        pending_membership_id (int | None | Unset):
        user_id (int | None | Unset):
        user_name (None | str | Unset):
    """

    id: int
    position: int
    invited_email: None | str | Unset = UNSET
    pending: bool | Unset = False
    pending_membership_id: int | None | Unset = UNSET
    user_id: int | None | Unset = UNSET
    user_name: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        position = self.position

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

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "position": position,
            }
        )
        if invited_email is not UNSET:
            field_dict["invited_email"] = invited_email
        if pending is not UNSET:
            field_dict["pending"] = pending
        if pending_membership_id is not UNSET:
            field_dict["pending_membership_id"] = pending_membership_id
        if user_id is not UNSET:
            field_dict["user_id"] = user_id
        if user_name is not UNSET:
            field_dict["user_name"] = user_name

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        position = d.pop("position")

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

        oncall_schedule_layer_participant_response = cls(
            id=id,
            position=position,
            invited_email=invited_email,
            pending=pending,
            pending_membership_id=pending_membership_id,
            user_id=user_id,
            user_name=user_name,
        )

        oncall_schedule_layer_participant_response.additional_properties = d
        return oncall_schedule_layer_participant_response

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
