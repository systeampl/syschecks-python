from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ingest_payload_custom_details_type_0 import (
        IngestPayloadCustomDetailsType0,
    )


T = TypeVar("T", bound="IngestPayload")


@_attrs_define
class IngestPayload:
    """
    Attributes:
        summary (str):
        severity (str | Unset):  Default: 'critical'.
        source (None | str | Unset):
        component (None | str | Unset):
        group (None | str | Unset):
        custom_details (IngestPayloadCustomDetailsType0 | None | Unset):
    """

    summary: str
    severity: str | Unset = "critical"
    source: None | str | Unset = UNSET
    component: None | str | Unset = UNSET
    group: None | str | Unset = UNSET
    custom_details: IngestPayloadCustomDetailsType0 | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.ingest_payload_custom_details_type_0 import (
            IngestPayloadCustomDetailsType0,
        )

        summary = self.summary

        severity = self.severity

        source: None | str | Unset
        if isinstance(self.source, Unset):
            source = UNSET
        else:
            source = self.source

        component: None | str | Unset
        if isinstance(self.component, Unset):
            component = UNSET
        else:
            component = self.component

        group: None | str | Unset
        if isinstance(self.group, Unset):
            group = UNSET
        else:
            group = self.group

        custom_details: dict[str, Any] | None | Unset
        if isinstance(self.custom_details, Unset):
            custom_details = UNSET
        elif isinstance(self.custom_details, IngestPayloadCustomDetailsType0):
            custom_details = self.custom_details.to_dict()
        else:
            custom_details = self.custom_details

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "summary": summary,
            }
        )
        if severity is not UNSET:
            field_dict["severity"] = severity
        if source is not UNSET:
            field_dict["source"] = source
        if component is not UNSET:
            field_dict["component"] = component
        if group is not UNSET:
            field_dict["group"] = group
        if custom_details is not UNSET:
            field_dict["custom_details"] = custom_details

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.ingest_payload_custom_details_type_0 import (
            IngestPayloadCustomDetailsType0,
        )

        d = dict(src_dict)
        summary = d.pop("summary")

        severity = d.pop("severity", UNSET)

        def _parse_source(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        source = _parse_source(d.pop("source", UNSET))

        def _parse_component(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        component = _parse_component(d.pop("component", UNSET))

        def _parse_group(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        group = _parse_group(d.pop("group", UNSET))

        def _parse_custom_details(
            data: object,
        ) -> IngestPayloadCustomDetailsType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                custom_details_type_0 = IngestPayloadCustomDetailsType0.from_dict(data)

                return custom_details_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(IngestPayloadCustomDetailsType0 | None | Unset, data)

        custom_details = _parse_custom_details(d.pop("custom_details", UNSET))

        ingest_payload = cls(
            summary=summary,
            severity=severity,
            source=source,
            component=component,
            group=group,
            custom_details=custom_details,
        )

        ingest_payload.additional_properties = d
        return ingest_payload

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
