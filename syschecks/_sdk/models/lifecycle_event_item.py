from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="LifecycleEventItem")


@_attrs_define
class LifecycleEventItem:
    """
    Attributes:
        id (int):
        resource_type (None | str | Unset):
        event_type (None | str | Unset):
        vendor (None | str | Unset):
        platform (None | str | Unset):
        region (None | str | Unset):
        resource_id (None | str | Unset):
        announced_at (None | str | Unset):
        effective_at (None | str | Unset):
        severity (None | str | Unset):
        replacements (Any | Unset):
        source_url (None | str | Unset):
        source_title (None | str | Unset):
        status (None | str | Unset):
    """

    id: int
    resource_type: None | str | Unset = UNSET
    event_type: None | str | Unset = UNSET
    vendor: None | str | Unset = UNSET
    platform: None | str | Unset = UNSET
    region: None | str | Unset = UNSET
    resource_id: None | str | Unset = UNSET
    announced_at: None | str | Unset = UNSET
    effective_at: None | str | Unset = UNSET
    severity: None | str | Unset = UNSET
    replacements: Any | Unset = UNSET
    source_url: None | str | Unset = UNSET
    source_title: None | str | Unset = UNSET
    status: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        resource_type: None | str | Unset
        if isinstance(self.resource_type, Unset):
            resource_type = UNSET
        else:
            resource_type = self.resource_type

        event_type: None | str | Unset
        if isinstance(self.event_type, Unset):
            event_type = UNSET
        else:
            event_type = self.event_type

        vendor: None | str | Unset
        if isinstance(self.vendor, Unset):
            vendor = UNSET
        else:
            vendor = self.vendor

        platform: None | str | Unset
        if isinstance(self.platform, Unset):
            platform = UNSET
        else:
            platform = self.platform

        region: None | str | Unset
        if isinstance(self.region, Unset):
            region = UNSET
        else:
            region = self.region

        resource_id: None | str | Unset
        if isinstance(self.resource_id, Unset):
            resource_id = UNSET
        else:
            resource_id = self.resource_id

        announced_at: None | str | Unset
        if isinstance(self.announced_at, Unset):
            announced_at = UNSET
        else:
            announced_at = self.announced_at

        effective_at: None | str | Unset
        if isinstance(self.effective_at, Unset):
            effective_at = UNSET
        else:
            effective_at = self.effective_at

        severity: None | str | Unset
        if isinstance(self.severity, Unset):
            severity = UNSET
        else:
            severity = self.severity

        replacements = self.replacements

        source_url: None | str | Unset
        if isinstance(self.source_url, Unset):
            source_url = UNSET
        else:
            source_url = self.source_url

        source_title: None | str | Unset
        if isinstance(self.source_title, Unset):
            source_title = UNSET
        else:
            source_title = self.source_title

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
            }
        )
        if resource_type is not UNSET:
            field_dict["resource_type"] = resource_type
        if event_type is not UNSET:
            field_dict["event_type"] = event_type
        if vendor is not UNSET:
            field_dict["vendor"] = vendor
        if platform is not UNSET:
            field_dict["platform"] = platform
        if region is not UNSET:
            field_dict["region"] = region
        if resource_id is not UNSET:
            field_dict["resource_id"] = resource_id
        if announced_at is not UNSET:
            field_dict["announced_at"] = announced_at
        if effective_at is not UNSET:
            field_dict["effective_at"] = effective_at
        if severity is not UNSET:
            field_dict["severity"] = severity
        if replacements is not UNSET:
            field_dict["replacements"] = replacements
        if source_url is not UNSET:
            field_dict["source_url"] = source_url
        if source_title is not UNSET:
            field_dict["source_title"] = source_title
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        def _parse_resource_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        resource_type = _parse_resource_type(d.pop("resource_type", UNSET))

        def _parse_event_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        event_type = _parse_event_type(d.pop("event_type", UNSET))

        def _parse_vendor(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        vendor = _parse_vendor(d.pop("vendor", UNSET))

        def _parse_platform(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        platform = _parse_platform(d.pop("platform", UNSET))

        def _parse_region(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        region = _parse_region(d.pop("region", UNSET))

        def _parse_resource_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        resource_id = _parse_resource_id(d.pop("resource_id", UNSET))

        def _parse_announced_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        announced_at = _parse_announced_at(d.pop("announced_at", UNSET))

        def _parse_effective_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        effective_at = _parse_effective_at(d.pop("effective_at", UNSET))

        def _parse_severity(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        severity = _parse_severity(d.pop("severity", UNSET))

        replacements = d.pop("replacements", UNSET)

        def _parse_source_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        source_url = _parse_source_url(d.pop("source_url", UNSET))

        def _parse_source_title(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        source_title = _parse_source_title(d.pop("source_title", UNSET))

        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))

        lifecycle_event_item = cls(
            id=id,
            resource_type=resource_type,
            event_type=event_type,
            vendor=vendor,
            platform=platform,
            region=region,
            resource_id=resource_id,
            announced_at=announced_at,
            effective_at=effective_at,
            severity=severity,
            replacements=replacements,
            source_url=source_url,
            source_title=source_title,
            status=status,
        )

        lifecycle_event_item.additional_properties = d
        return lifecycle_event_item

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
