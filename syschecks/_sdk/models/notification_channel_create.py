from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.channel_type import ChannelType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.notification_channel_create_config import (
        NotificationChannelCreateConfig,
    )


T = TypeVar("T", bound="NotificationChannelCreate")


@_attrs_define
class NotificationChannelCreate:
    """
    Attributes:
        channel_type (ChannelType):
        config (NotificationChannelCreateConfig):
        name (str):
        is_active (bool | Unset):  Default: True.
        organization_id (int | None | Unset):
    """

    channel_type: ChannelType
    config: NotificationChannelCreateConfig
    name: str
    is_active: bool | Unset = True
    organization_id: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        channel_type = self.channel_type.value

        config = self.config.to_dict()

        name = self.name

        is_active = self.is_active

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
                "config": config,
                "name": name,
            }
        )
        if is_active is not UNSET:
            field_dict["is_active"] = is_active
        if organization_id is not UNSET:
            field_dict["organization_id"] = organization_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.notification_channel_create_config import (
            NotificationChannelCreateConfig,
        )

        d = dict(src_dict)
        channel_type = ChannelType(d.pop("channel_type"))

        config = NotificationChannelCreateConfig.from_dict(d.pop("config"))

        name = d.pop("name")

        is_active = d.pop("is_active", UNSET)

        def _parse_organization_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        organization_id = _parse_organization_id(d.pop("organization_id", UNSET))

        notification_channel_create = cls(
            channel_type=channel_type,
            config=config,
            name=name,
            is_active=is_active,
            organization_id=organization_id,
        )

        notification_channel_create.additional_properties = d
        return notification_channel_create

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
