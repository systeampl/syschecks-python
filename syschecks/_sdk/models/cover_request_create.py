from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CoverRequestCreate")


@_attrs_define
class CoverRequestCreate:
    """A planned request names its window. An urgent one ("I'm unavailable") does not: it covers
    the caller's current shift from now until it ends (at most 24 hours), and the times are
    ignored. `target_user_ids` asks only those people (empty: everyone who could cover);
    `emergency` (urgent only) tells the team leads or admins at once.

        Attributes:
            emergency (bool | Unset):  Default: False.
            end_time (None | str | Unset):
            message (None | str | Unset):
            start_time (None | str | Unset):
            target_user_ids (list[int] | None | Unset):
            urgent (bool | Unset):  Default: False.
    """

    emergency: bool | Unset = False
    end_time: None | str | Unset = UNSET
    message: None | str | Unset = UNSET
    start_time: None | str | Unset = UNSET
    target_user_ids: list[int] | None | Unset = UNSET
    urgent: bool | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        emergency = self.emergency

        end_time: None | str | Unset
        if isinstance(self.end_time, Unset):
            end_time = UNSET
        else:
            end_time = self.end_time

        message: None | str | Unset
        if isinstance(self.message, Unset):
            message = UNSET
        else:
            message = self.message

        start_time: None | str | Unset
        if isinstance(self.start_time, Unset):
            start_time = UNSET
        else:
            start_time = self.start_time

        target_user_ids: list[int] | None | Unset
        if isinstance(self.target_user_ids, Unset):
            target_user_ids = UNSET
        elif isinstance(self.target_user_ids, list):
            target_user_ids = self.target_user_ids

        else:
            target_user_ids = self.target_user_ids

        urgent = self.urgent

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if emergency is not UNSET:
            field_dict["emergency"] = emergency
        if end_time is not UNSET:
            field_dict["end_time"] = end_time
        if message is not UNSET:
            field_dict["message"] = message
        if start_time is not UNSET:
            field_dict["start_time"] = start_time
        if target_user_ids is not UNSET:
            field_dict["target_user_ids"] = target_user_ids
        if urgent is not UNSET:
            field_dict["urgent"] = urgent

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        emergency = d.pop("emergency", UNSET)

        def _parse_end_time(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        end_time = _parse_end_time(d.pop("end_time", UNSET))

        def _parse_message(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        message = _parse_message(d.pop("message", UNSET))

        def _parse_start_time(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        start_time = _parse_start_time(d.pop("start_time", UNSET))

        def _parse_target_user_ids(data: object) -> list[int] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                target_user_ids_type_0 = cast(list[int], data)

                return target_user_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int] | None | Unset, data)

        target_user_ids = _parse_target_user_ids(d.pop("target_user_ids", UNSET))

        urgent = d.pop("urgent", UNSET)

        cover_request_create = cls(
            emergency=emergency,
            end_time=end_time,
            message=message,
            start_time=start_time,
            target_user_ids=target_user_ids,
            urgent=urgent,
        )

        cover_request_create.additional_properties = d
        return cover_request_create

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
