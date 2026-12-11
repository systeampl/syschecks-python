from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="LifecycleWatchUpsert")


@_attrs_define
class LifecycleWatchUpsert:
    """
    Attributes:
        vendor (str):
        channel_ids (list[int] | None | Unset):
        notify_30d (bool | Unset):  Default: True.
        notify_7d (bool | Unset):  Default: True.
        notify_90d (bool | Unset):  Default: True.
        notify_on_new (bool | Unset):  Default: True.
        platform (None | str | Unset):
        resource_id (None | str | Unset):
        resource_type (str | Unset):  Default: 'ai_model'.
    """

    vendor: str
    channel_ids: list[int] | None | Unset = UNSET
    notify_30d: bool | Unset = True
    notify_7d: bool | Unset = True
    notify_90d: bool | Unset = True
    notify_on_new: bool | Unset = True
    platform: None | str | Unset = UNSET
    resource_id: None | str | Unset = UNSET
    resource_type: str | Unset = "ai_model"
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        vendor = self.vendor

        channel_ids: list[int] | None | Unset
        if isinstance(self.channel_ids, Unset):
            channel_ids = UNSET
        elif isinstance(self.channel_ids, list):
            channel_ids = self.channel_ids

        else:
            channel_ids = self.channel_ids

        notify_30d = self.notify_30d

        notify_7d = self.notify_7d

        notify_90d = self.notify_90d

        notify_on_new = self.notify_on_new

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

        resource_type = self.resource_type

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "vendor": vendor,
            }
        )
        if channel_ids is not UNSET:
            field_dict["channel_ids"] = channel_ids
        if notify_30d is not UNSET:
            field_dict["notify_30d"] = notify_30d
        if notify_7d is not UNSET:
            field_dict["notify_7d"] = notify_7d
        if notify_90d is not UNSET:
            field_dict["notify_90d"] = notify_90d
        if notify_on_new is not UNSET:
            field_dict["notify_on_new"] = notify_on_new
        if platform is not UNSET:
            field_dict["platform"] = platform
        if resource_id is not UNSET:
            field_dict["resource_id"] = resource_id
        if resource_type is not UNSET:
            field_dict["resource_type"] = resource_type

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        vendor = d.pop("vendor")

        def _parse_channel_ids(data: object) -> list[int] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                channel_ids_type_0 = cast(list[int], data)

                return channel_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int] | None | Unset, data)

        channel_ids = _parse_channel_ids(d.pop("channel_ids", UNSET))

        notify_30d = d.pop("notify_30d", UNSET)

        notify_7d = d.pop("notify_7d", UNSET)

        notify_90d = d.pop("notify_90d", UNSET)

        notify_on_new = d.pop("notify_on_new", UNSET)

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

        resource_type = d.pop("resource_type", UNSET)

        lifecycle_watch_upsert = cls(
            vendor=vendor,
            channel_ids=channel_ids,
            notify_30d=notify_30d,
            notify_7d=notify_7d,
            notify_90d=notify_90d,
            notify_on_new=notify_on_new,
            platform=platform,
            resource_id=resource_id,
            resource_type=resource_type,
        )

        lifecycle_watch_upsert.additional_properties = d
        return lifecycle_watch_upsert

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
