from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="CheckAgentEventResponse")


@_attrs_define
class CheckAgentEventResponse:
    """
    Attributes:
        agent_name (str):
        created_at (str):
        event (str):
        id (int):
        agent_id (int | None | Unset):
        last_seen_at (None | str | Unset):
    """

    agent_name: str
    created_at: str
    event: str
    id: int
    agent_id: int | None | Unset = UNSET
    last_seen_at: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        agent_name = self.agent_name

        created_at = self.created_at

        event = self.event

        id = self.id

        agent_id: int | None | Unset
        if isinstance(self.agent_id, Unset):
            agent_id = UNSET
        else:
            agent_id = self.agent_id

        last_seen_at: None | str | Unset
        if isinstance(self.last_seen_at, Unset):
            last_seen_at = UNSET
        else:
            last_seen_at = self.last_seen_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "agent_name": agent_name,
                "created_at": created_at,
                "event": event,
                "id": id,
            }
        )
        if agent_id is not UNSET:
            field_dict["agent_id"] = agent_id
        if last_seen_at is not UNSET:
            field_dict["last_seen_at"] = last_seen_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        agent_name = d.pop("agent_name")

        created_at = d.pop("created_at")

        event = d.pop("event")

        id = d.pop("id")

        def _parse_agent_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        agent_id = _parse_agent_id(d.pop("agent_id", UNSET))

        def _parse_last_seen_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        last_seen_at = _parse_last_seen_at(d.pop("last_seen_at", UNSET))

        check_agent_event_response = cls(
            agent_name=agent_name,
            created_at=created_at,
            event=event,
            id=id,
            agent_id=agent_id,
            last_seen_at=last_seen_at,
        )

        check_agent_event_response.additional_properties = d
        return check_agent_event_response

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
