from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.create_change_event_body_metadata_type_0 import (
        CreateChangeEventBodyMetadataType0,
    )


T = TypeVar("T", bound="CreateChangeEventBody")


@_attrs_define
class CreateChangeEventBody:
    """
    Attributes:
        organization_id (int):
        event_type (str):
        source (str):
        service_name (str):
        description (None | str | Unset):
        revision (None | str | Unset):
        url (None | str | Unset):
        triggered_by (None | str | Unset):
        metadata (CreateChangeEventBodyMetadataType0 | None | Unset):
        created_at (datetime.datetime | None | Unset):
    """

    organization_id: int
    event_type: str
    source: str
    service_name: str
    description: None | str | Unset = UNSET
    revision: None | str | Unset = UNSET
    url: None | str | Unset = UNSET
    triggered_by: None | str | Unset = UNSET
    metadata: CreateChangeEventBodyMetadataType0 | None | Unset = UNSET
    created_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.create_change_event_body_metadata_type_0 import (
            CreateChangeEventBodyMetadataType0,
        )

        organization_id = self.organization_id

        event_type = self.event_type

        source = self.source

        service_name = self.service_name

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        revision: None | str | Unset
        if isinstance(self.revision, Unset):
            revision = UNSET
        else:
            revision = self.revision

        url: None | str | Unset
        if isinstance(self.url, Unset):
            url = UNSET
        else:
            url = self.url

        triggered_by: None | str | Unset
        if isinstance(self.triggered_by, Unset):
            triggered_by = UNSET
        else:
            triggered_by = self.triggered_by

        metadata: dict[str, Any] | None | Unset
        if isinstance(self.metadata, Unset):
            metadata = UNSET
        elif isinstance(self.metadata, CreateChangeEventBodyMetadataType0):
            metadata = self.metadata.to_dict()
        else:
            metadata = self.metadata

        created_at: None | str | Unset
        if isinstance(self.created_at, Unset):
            created_at = UNSET
        elif isinstance(self.created_at, datetime.datetime):
            created_at = self.created_at.isoformat()
        else:
            created_at = self.created_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "organization_id": organization_id,
                "event_type": event_type,
                "source": source,
                "service_name": service_name,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if revision is not UNSET:
            field_dict["revision"] = revision
        if url is not UNSET:
            field_dict["url"] = url
        if triggered_by is not UNSET:
            field_dict["triggered_by"] = triggered_by
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if created_at is not UNSET:
            field_dict["created_at"] = created_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.create_change_event_body_metadata_type_0 import (
            CreateChangeEventBodyMetadataType0,
        )

        d = dict(src_dict)
        organization_id = d.pop("organization_id")

        event_type = d.pop("event_type")

        source = d.pop("source")

        service_name = d.pop("service_name")

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_revision(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        revision = _parse_revision(d.pop("revision", UNSET))

        def _parse_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        url = _parse_url(d.pop("url", UNSET))

        def _parse_triggered_by(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        triggered_by = _parse_triggered_by(d.pop("triggered_by", UNSET))

        def _parse_metadata(
            data: object,
        ) -> CreateChangeEventBodyMetadataType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                metadata_type_0 = CreateChangeEventBodyMetadataType0.from_dict(data)

                return metadata_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreateChangeEventBodyMetadataType0 | None | Unset, data)

        metadata = _parse_metadata(d.pop("metadata", UNSET))

        def _parse_created_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                created_at_type_0 = isoparse(data)

                return created_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        created_at = _parse_created_at(d.pop("created_at", UNSET))

        create_change_event_body = cls(
            organization_id=organization_id,
            event_type=event_type,
            source=source,
            service_name=service_name,
            description=description,
            revision=revision,
            url=url,
            triggered_by=triggered_by,
            metadata=metadata,
            created_at=created_at,
        )

        create_change_event_body.additional_properties = d
        return create_change_event_body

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
