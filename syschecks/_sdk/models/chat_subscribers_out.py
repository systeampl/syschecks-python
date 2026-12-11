from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.chat_subscriber_out import ChatSubscriberOut
    from ..models.chat_subscribers_out_counts import ChatSubscribersOutCounts


T = TypeVar("T", bound="ChatSubscribersOut")


@_attrs_define
class ChatSubscribersOut:
    """
    Attributes:
        counts (ChatSubscribersOutCounts):
        subscribers (list[ChatSubscriberOut]):
    """

    counts: ChatSubscribersOutCounts
    subscribers: list[ChatSubscriberOut]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        counts = self.counts.to_dict()

        subscribers = []
        for subscribers_item_data in self.subscribers:
            subscribers_item = subscribers_item_data.to_dict()
            subscribers.append(subscribers_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "counts": counts,
                "subscribers": subscribers,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.chat_subscriber_out import ChatSubscriberOut
        from ..models.chat_subscribers_out_counts import ChatSubscribersOutCounts

        d = dict(src_dict)
        counts = ChatSubscribersOutCounts.from_dict(d.pop("counts"))

        subscribers = []
        _subscribers = d.pop("subscribers")
        for subscribers_item_data in _subscribers:
            subscribers_item = ChatSubscriberOut.from_dict(subscribers_item_data)

            subscribers.append(subscribers_item)

        chat_subscribers_out = cls(
            counts=counts,
            subscribers=subscribers,
        )

        chat_subscribers_out.additional_properties = d
        return chat_subscribers_out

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
