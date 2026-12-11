from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="ChatSubscriberOut")


@_attrs_define
class ChatSubscriberOut:
    """
    Attributes:
        failure_count (int):
        id (int):
        is_active (bool):
        provider (str):
        channel_name (None | str | Unset):
        created_at (None | str | Unset):
        disabled_reason (None | str | Unset):
        last_success_at (None | str | Unset):
        team_name (None | str | Unset):
    """

    failure_count: int
    id: int
    is_active: bool
    provider: str
    channel_name: None | str | Unset = UNSET
    created_at: None | str | Unset = UNSET
    disabled_reason: None | str | Unset = UNSET
    last_success_at: None | str | Unset = UNSET
    team_name: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        failure_count = self.failure_count

        id = self.id

        is_active = self.is_active

        provider = self.provider

        channel_name: None | str | Unset
        if isinstance(self.channel_name, Unset):
            channel_name = UNSET
        else:
            channel_name = self.channel_name

        created_at: None | str | Unset
        if isinstance(self.created_at, Unset):
            created_at = UNSET
        else:
            created_at = self.created_at

        disabled_reason: None | str | Unset
        if isinstance(self.disabled_reason, Unset):
            disabled_reason = UNSET
        else:
            disabled_reason = self.disabled_reason

        last_success_at: None | str | Unset
        if isinstance(self.last_success_at, Unset):
            last_success_at = UNSET
        else:
            last_success_at = self.last_success_at

        team_name: None | str | Unset
        if isinstance(self.team_name, Unset):
            team_name = UNSET
        else:
            team_name = self.team_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "failure_count": failure_count,
                "id": id,
                "is_active": is_active,
                "provider": provider,
            }
        )
        if channel_name is not UNSET:
            field_dict["channel_name"] = channel_name
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if disabled_reason is not UNSET:
            field_dict["disabled_reason"] = disabled_reason
        if last_success_at is not UNSET:
            field_dict["last_success_at"] = last_success_at
        if team_name is not UNSET:
            field_dict["team_name"] = team_name

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        failure_count = d.pop("failure_count")

        id = d.pop("id")

        is_active = d.pop("is_active")

        provider = d.pop("provider")

        def _parse_channel_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        channel_name = _parse_channel_name(d.pop("channel_name", UNSET))

        def _parse_created_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        created_at = _parse_created_at(d.pop("created_at", UNSET))

        def _parse_disabled_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        disabled_reason = _parse_disabled_reason(d.pop("disabled_reason", UNSET))

        def _parse_last_success_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        last_success_at = _parse_last_success_at(d.pop("last_success_at", UNSET))

        def _parse_team_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        team_name = _parse_team_name(d.pop("team_name", UNSET))

        chat_subscriber_out = cls(
            failure_count=failure_count,
            id=id,
            is_active=is_active,
            provider=provider,
            channel_name=channel_name,
            created_at=created_at,
            disabled_reason=disabled_reason,
            last_success_at=last_success_at,
            team_name=team_name,
        )

        chat_subscriber_out.additional_properties = d
        return chat_subscriber_out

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
