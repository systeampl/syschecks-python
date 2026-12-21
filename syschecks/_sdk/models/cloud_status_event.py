from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.cloud_status_incident_ref import CloudStatusIncidentRef


T = TypeVar("T", bound="CloudStatusEvent")


@_attrs_define
class CloudStatusEvent:
    """
    Attributes:
        new_status (str):
        observed_at (str):
        source (str):
        incident_refs (list[CloudStatusIncidentRef] | Unset):
        old_status (None | str | Unset):
        reported_at (None | str | Unset):
        summary (None | str | Unset):
    """

    new_status: str
    observed_at: str
    source: str
    incident_refs: list[CloudStatusIncidentRef] | Unset = UNSET
    old_status: None | str | Unset = UNSET
    reported_at: None | str | Unset = UNSET
    summary: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        new_status = self.new_status

        observed_at = self.observed_at

        source = self.source

        incident_refs: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.incident_refs, Unset):
            incident_refs = []
            for incident_refs_item_data in self.incident_refs:
                incident_refs_item = incident_refs_item_data.to_dict()
                incident_refs.append(incident_refs_item)

        old_status: None | str | Unset
        if isinstance(self.old_status, Unset):
            old_status = UNSET
        else:
            old_status = self.old_status

        reported_at: None | str | Unset
        if isinstance(self.reported_at, Unset):
            reported_at = UNSET
        else:
            reported_at = self.reported_at

        summary: None | str | Unset
        if isinstance(self.summary, Unset):
            summary = UNSET
        else:
            summary = self.summary

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "new_status": new_status,
                "observed_at": observed_at,
                "source": source,
            }
        )
        if incident_refs is not UNSET:
            field_dict["incident_refs"] = incident_refs
        if old_status is not UNSET:
            field_dict["old_status"] = old_status
        if reported_at is not UNSET:
            field_dict["reported_at"] = reported_at
        if summary is not UNSET:
            field_dict["summary"] = summary

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.cloud_status_incident_ref import CloudStatusIncidentRef

        d = dict(src_dict)
        new_status = d.pop("new_status")

        observed_at = d.pop("observed_at")

        source = d.pop("source")

        _incident_refs = d.pop("incident_refs", UNSET)
        incident_refs: list[CloudStatusIncidentRef] | Unset = UNSET
        if _incident_refs is not UNSET:
            incident_refs = []
            for incident_refs_item_data in _incident_refs:
                incident_refs_item = CloudStatusIncidentRef.from_dict(
                    incident_refs_item_data
                )

                incident_refs.append(incident_refs_item)

        def _parse_old_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        old_status = _parse_old_status(d.pop("old_status", UNSET))

        def _parse_reported_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reported_at = _parse_reported_at(d.pop("reported_at", UNSET))

        def _parse_summary(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        summary = _parse_summary(d.pop("summary", UNSET))

        cloud_status_event = cls(
            new_status=new_status,
            observed_at=observed_at,
            source=source,
            incident_refs=incident_refs,
            old_status=old_status,
            reported_at=reported_at,
            summary=summary,
        )

        cloud_status_event.additional_properties = d
        return cloud_status_event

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
