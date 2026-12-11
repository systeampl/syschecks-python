from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.cloud_incident import CloudIncident
    from ..models.cloud_provider_status_item_scheduled_maintenances_item import (
        CloudProviderStatusItemScheduledMaintenancesItem,
    )


T = TypeVar("T", bound="CloudProviderStatusItem")


@_attrs_define
class CloudProviderStatusItem:
    """
    Attributes:
        provider (str):
        status (str):
        incidents (list[CloudIncident] | Unset):
        last_checked (None | str | Unset):
        scheduled_maintenances (list[CloudProviderStatusItemScheduledMaintenancesItem] | Unset):
        source_url (None | str | Unset):
        summary (None | str | Unset):
    """

    provider: str
    status: str
    incidents: list[CloudIncident] | Unset = UNSET
    last_checked: None | str | Unset = UNSET
    scheduled_maintenances: (
        list[CloudProviderStatusItemScheduledMaintenancesItem] | Unset
    ) = UNSET
    source_url: None | str | Unset = UNSET
    summary: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        provider = self.provider

        status = self.status

        incidents: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.incidents, Unset):
            incidents = []
            for incidents_item_data in self.incidents:
                incidents_item = incidents_item_data.to_dict()
                incidents.append(incidents_item)

        last_checked: None | str | Unset
        if isinstance(self.last_checked, Unset):
            last_checked = UNSET
        else:
            last_checked = self.last_checked

        scheduled_maintenances: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.scheduled_maintenances, Unset):
            scheduled_maintenances = []
            for scheduled_maintenances_item_data in self.scheduled_maintenances:
                scheduled_maintenances_item = scheduled_maintenances_item_data.to_dict()
                scheduled_maintenances.append(scheduled_maintenances_item)

        source_url: None | str | Unset
        if isinstance(self.source_url, Unset):
            source_url = UNSET
        else:
            source_url = self.source_url

        summary: None | str | Unset
        if isinstance(self.summary, Unset):
            summary = UNSET
        else:
            summary = self.summary

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "provider": provider,
                "status": status,
            }
        )
        if incidents is not UNSET:
            field_dict["incidents"] = incidents
        if last_checked is not UNSET:
            field_dict["last_checked"] = last_checked
        if scheduled_maintenances is not UNSET:
            field_dict["scheduled_maintenances"] = scheduled_maintenances
        if source_url is not UNSET:
            field_dict["source_url"] = source_url
        if summary is not UNSET:
            field_dict["summary"] = summary

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.cloud_incident import CloudIncident
        from ..models.cloud_provider_status_item_scheduled_maintenances_item import (
            CloudProviderStatusItemScheduledMaintenancesItem,
        )

        d = dict(src_dict)
        provider = d.pop("provider")

        status = d.pop("status")

        _incidents = d.pop("incidents", UNSET)
        incidents: list[CloudIncident] | Unset = UNSET
        if _incidents is not UNSET:
            incidents = []
            for incidents_item_data in _incidents:
                incidents_item = CloudIncident.from_dict(incidents_item_data)

                incidents.append(incidents_item)

        def _parse_last_checked(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        last_checked = _parse_last_checked(d.pop("last_checked", UNSET))

        _scheduled_maintenances = d.pop("scheduled_maintenances", UNSET)
        scheduled_maintenances: (
            list[CloudProviderStatusItemScheduledMaintenancesItem] | Unset
        ) = UNSET
        if _scheduled_maintenances is not UNSET:
            scheduled_maintenances = []
            for scheduled_maintenances_item_data in _scheduled_maintenances:
                scheduled_maintenances_item = (
                    CloudProviderStatusItemScheduledMaintenancesItem.from_dict(
                        scheduled_maintenances_item_data
                    )
                )

                scheduled_maintenances.append(scheduled_maintenances_item)

        def _parse_source_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        source_url = _parse_source_url(d.pop("source_url", UNSET))

        def _parse_summary(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        summary = _parse_summary(d.pop("summary", UNSET))

        cloud_provider_status_item = cls(
            provider=provider,
            status=status,
            incidents=incidents,
            last_checked=last_checked,
            scheduled_maintenances=scheduled_maintenances,
            source_url=source_url,
            summary=summary,
        )

        cloud_provider_status_item.additional_properties = d
        return cloud_provider_status_item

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
