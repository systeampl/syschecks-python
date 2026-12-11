from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="LifecycleWatchResponse")


@_attrs_define
class LifecycleWatchResponse:
    """
    Attributes:
        id (int):
        notify_30d (bool):
        notify_7d (bool):
        notify_90d (bool):
        notify_on_new (bool):
        organization_id (int):
        resource_type (str):
        user_id (int):
        channel_ids (list[int] | Unset):
        channel_names (list[str] | Unset):
        created_at (None | str | Unset):
        platform (None | str | Unset):
        resource_id (None | str | Unset):
        vendor (None | str | Unset):
    """

    id: int
    notify_30d: bool
    notify_7d: bool
    notify_90d: bool
    notify_on_new: bool
    organization_id: int
    resource_type: str
    user_id: int
    channel_ids: list[int] | Unset = UNSET
    channel_names: list[str] | Unset = UNSET
    created_at: None | str | Unset = UNSET
    platform: None | str | Unset = UNSET
    resource_id: None | str | Unset = UNSET
    vendor: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        notify_30d = self.notify_30d

        notify_7d = self.notify_7d

        notify_90d = self.notify_90d

        notify_on_new = self.notify_on_new

        organization_id = self.organization_id

        resource_type = self.resource_type

        user_id = self.user_id

        channel_ids: list[int] | Unset = UNSET
        if not isinstance(self.channel_ids, Unset):
            channel_ids = self.channel_ids

        channel_names: list[str] | Unset = UNSET
        if not isinstance(self.channel_names, Unset):
            channel_names = self.channel_names

        created_at: None | str | Unset
        if isinstance(self.created_at, Unset):
            created_at = UNSET
        else:
            created_at = self.created_at

        platform: None | str | Unset
        if isinstance(self.platform, Unset):
            platform = UNSET
        else:
            platform = self.platform

        resource_id: None | str | Unset
        if isinstance(self.resource_id, Unset):
            resource_id = UNSET
        else:
            resource_id = self.resource_id

        vendor: None | str | Unset
        if isinstance(self.vendor, Unset):
            vendor = UNSET
        else:
            vendor = self.vendor

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "notify_30d": notify_30d,
                "notify_7d": notify_7d,
                "notify_90d": notify_90d,
                "notify_on_new": notify_on_new,
                "organization_id": organization_id,
                "resource_type": resource_type,
                "user_id": user_id,
            }
        )
        if channel_ids is not UNSET:
            field_dict["channel_ids"] = channel_ids
        if channel_names is not UNSET:
            field_dict["channel_names"] = channel_names
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if platform is not UNSET:
            field_dict["platform"] = platform
        if resource_id is not UNSET:
            field_dict["resource_id"] = resource_id
        if vendor is not UNSET:
            field_dict["vendor"] = vendor

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        notify_30d = d.pop("notify_30d")

        notify_7d = d.pop("notify_7d")

        notify_90d = d.pop("notify_90d")

        notify_on_new = d.pop("notify_on_new")

        organization_id = d.pop("organization_id")

        resource_type = d.pop("resource_type")

        user_id = d.pop("user_id")

        channel_ids = cast(list[int], d.pop("channel_ids", UNSET))

        channel_names = cast(list[str], d.pop("channel_names", UNSET))

        def _parse_created_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        created_at = _parse_created_at(d.pop("created_at", UNSET))

        def _parse_platform(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        platform = _parse_platform(d.pop("platform", UNSET))

        def _parse_resource_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        resource_id = _parse_resource_id(d.pop("resource_id", UNSET))

        def _parse_vendor(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        vendor = _parse_vendor(d.pop("vendor", UNSET))

        lifecycle_watch_response = cls(
            id=id,
            notify_30d=notify_30d,
            notify_7d=notify_7d,
            notify_90d=notify_90d,
            notify_on_new=notify_on_new,
            organization_id=organization_id,
            resource_type=resource_type,
            user_id=user_id,
            channel_ids=channel_ids,
            channel_names=channel_names,
            created_at=created_at,
            platform=platform,
            resource_id=resource_id,
            vendor=vendor,
        )

        lifecycle_watch_response.additional_properties = d
        return lifecycle_watch_response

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
