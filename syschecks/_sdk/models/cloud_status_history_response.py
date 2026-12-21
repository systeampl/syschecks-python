from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.cloud_status_event import CloudStatusEvent


T = TypeVar("T", bound="CloudStatusHistoryResponse")


@_attrs_define
class CloudStatusHistoryResponse:
    """
    Attributes:
        days (int):
        events (list[CloudStatusEvent]):
        provider (str):
        truncated (bool):
    """

    days: int
    events: list[CloudStatusEvent]
    provider: str
    truncated: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        days = self.days

        events = []
        for events_item_data in self.events:
            events_item = events_item_data.to_dict()
            events.append(events_item)

        provider = self.provider

        truncated = self.truncated

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "days": days,
                "events": events,
                "provider": provider,
                "truncated": truncated,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.cloud_status_event import CloudStatusEvent

        d = dict(src_dict)
        days = d.pop("days")

        events = []
        _events = d.pop("events")
        for events_item_data in _events:
            events_item = CloudStatusEvent.from_dict(events_item_data)

            events.append(events_item)

        provider = d.pop("provider")

        truncated = d.pop("truncated")

        cloud_status_history_response = cls(
            days=days,
            events=events,
            provider=provider,
            truncated=truncated,
        )

        cloud_status_history_response.additional_properties = d
        return cloud_status_history_response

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
