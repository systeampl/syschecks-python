from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.channel_type import ChannelType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.notification_channel_response_config_type_0 import (
        NotificationChannelResponseConfigType0,
    )


T = TypeVar("T", bound="NotificationChannelResponse")


@_attrs_define
class NotificationChannelResponse:
    """
    Attributes:
        channel_type (ChannelType):
        created_at (str):
        id (int):
        is_active (bool):
        name (str):
        updated_at (str):
        user_id (int):
        config (None | NotificationChannelResponseConfigType0 | Unset):
        organization_id (int | None | Unset):
        organization_name (None | str | Unset):
        owner_email (None | str | Unset):
    """

    channel_type: ChannelType
    created_at: str
    id: int
    is_active: bool
    name: str
    updated_at: str
    user_id: int
    config: None | NotificationChannelResponseConfigType0 | Unset = UNSET
    organization_id: int | None | Unset = UNSET
    organization_name: None | str | Unset = UNSET
    owner_email: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.notification_channel_response_config_type_0 import (
            NotificationChannelResponseConfigType0,
        )

        channel_type = self.channel_type.value

        created_at = self.created_at

        id = self.id

        is_active = self.is_active

        name = self.name

        updated_at = self.updated_at

        user_id = self.user_id

        config: dict[str, Any] | None | Unset
        if isinstance(self.config, Unset):
            config = UNSET
        elif isinstance(self.config, NotificationChannelResponseConfigType0):
            config = self.config.to_dict()
        else:
            config = self.config

        organization_id: int | None | Unset
        if isinstance(self.organization_id, Unset):
            organization_id = UNSET
        else:
            organization_id = self.organization_id

        organization_name: None | str | Unset
        if isinstance(self.organization_name, Unset):
            organization_name = UNSET
        else:
            organization_name = self.organization_name

        owner_email: None | str | Unset
        if isinstance(self.owner_email, Unset):
            owner_email = UNSET
        else:
            owner_email = self.owner_email

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "channel_type": channel_type,
                "created_at": created_at,
                "id": id,
                "is_active": is_active,
                "name": name,
                "updated_at": updated_at,
                "user_id": user_id,
            }
        )
        if config is not UNSET:
            field_dict["config"] = config
        if organization_id is not UNSET:
            field_dict["organization_id"] = organization_id
        if organization_name is not UNSET:
            field_dict["organization_name"] = organization_name
        if owner_email is not UNSET:
            field_dict["owner_email"] = owner_email

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.notification_channel_response_config_type_0 import (
            NotificationChannelResponseConfigType0,
        )

        d = dict(src_dict)
        channel_type = ChannelType(d.pop("channel_type"))

        created_at = d.pop("created_at")

        id = d.pop("id")

        is_active = d.pop("is_active")

        name = d.pop("name")

        updated_at = d.pop("updated_at")

        user_id = d.pop("user_id")

        def _parse_config(
            data: object,
        ) -> None | NotificationChannelResponseConfigType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                config_type_0 = NotificationChannelResponseConfigType0.from_dict(data)

                return config_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | NotificationChannelResponseConfigType0 | Unset, data)

        config = _parse_config(d.pop("config", UNSET))

        def _parse_organization_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        organization_id = _parse_organization_id(d.pop("organization_id", UNSET))

        def _parse_organization_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        organization_name = _parse_organization_name(d.pop("organization_name", UNSET))

        def _parse_owner_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        owner_email = _parse_owner_email(d.pop("owner_email", UNSET))

        notification_channel_response = cls(
            channel_type=channel_type,
            created_at=created_at,
            id=id,
            is_active=is_active,
            name=name,
            updated_at=updated_at,
            user_id=user_id,
            config=config,
            organization_id=organization_id,
            organization_name=organization_name,
            owner_email=owner_email,
        )

        notification_channel_response.additional_properties = d
        return notification_channel_response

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
