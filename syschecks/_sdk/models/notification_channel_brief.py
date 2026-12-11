from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.channel_type import ChannelType
from ..types import UNSET, Unset

T = TypeVar("T", bound="NotificationChannelBrief")


@_attrs_define
class NotificationChannelBrief:
    """Brief channel info for embedding in Check responses.

    Attributes:
        channel_type (ChannelType):
        id (int):
        is_active (bool):
        name (str):
        is_org_channel (bool | Unset):  Default: False.
        organization_id (int | None | Unset):
    """

    channel_type: ChannelType
    id: int
    is_active: bool
    name: str
    is_org_channel: bool | Unset = False
    organization_id: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        channel_type = self.channel_type.value

        id = self.id

        is_active = self.is_active

        name = self.name

        is_org_channel = self.is_org_channel

        organization_id: int | None | Unset
        if isinstance(self.organization_id, Unset):
            organization_id = UNSET
        else:
            organization_id = self.organization_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "channel_type": channel_type,
                "id": id,
                "is_active": is_active,
                "name": name,
            }
        )
        if is_org_channel is not UNSET:
            field_dict["is_org_channel"] = is_org_channel
        if organization_id is not UNSET:
            field_dict["organization_id"] = organization_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        channel_type = ChannelType(d.pop("channel_type"))

        id = d.pop("id")

        is_active = d.pop("is_active")

        name = d.pop("name")

        is_org_channel = d.pop("is_org_channel", UNSET)

        def _parse_organization_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        organization_id = _parse_organization_id(d.pop("organization_id", UNSET))

        notification_channel_brief = cls(
            channel_type=channel_type,
            id=id,
            is_active=is_active,
            name=name,
            is_org_channel=is_org_channel,
            organization_id=organization_id,
        )

        notification_channel_brief.additional_properties = d
        return notification_channel_brief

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
