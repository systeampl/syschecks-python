from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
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
        event_type (str):
        organization_id (int):
        service_name (str):
        source (str):
        created_at (None | str | Unset):
        description (None | str | Unset):
        metadata (CreateChangeEventBodyMetadataType0 | None | Unset):
        revision (None | str | Unset):
        triggered_by (None | str | Unset):
        url (None | str | Unset):
    """

    event_type: str
    organization_id: int
    service_name: str
    source: str
    created_at: None | str | Unset = UNSET
    description: None | str | Unset = UNSET
    metadata: CreateChangeEventBodyMetadataType0 | None | Unset = UNSET
    revision: None | str | Unset = UNSET
    triggered_by: None | str | Unset = UNSET
    url: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.create_change_event_body_metadata_type_0 import (
            CreateChangeEventBodyMetadataType0,
        )

        event_type = self.event_type

        organization_id = self.organization_id

        service_name = self.service_name

        source = self.source

        created_at: None | str | Unset
        if isinstance(self.created_at, Unset):
            created_at = UNSET
        else:
            created_at = self.created_at

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        metadata: dict[str, Any] | None | Unset
        if isinstance(self.metadata, Unset):
            metadata = UNSET
        elif isinstance(self.metadata, CreateChangeEventBodyMetadataType0):
            metadata = self.metadata.to_dict()
        else:
            metadata = self.metadata

        revision: None | str | Unset
        if isinstance(self.revision, Unset):
            revision = UNSET
        else:
            revision = self.revision

        triggered_by: None | str | Unset
        if isinstance(self.triggered_by, Unset):
            triggered_by = UNSET
        else:
            triggered_by = self.triggered_by

        url: None | str | Unset
        if isinstance(self.url, Unset):
            url = UNSET
        else:
            url = self.url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "event_type": event_type,
                "organization_id": organization_id,
                "service_name": service_name,
                "source": source,
            }
        )
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if description is not UNSET:
            field_dict["description"] = description
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if revision is not UNSET:
            field_dict["revision"] = revision
        if triggered_by is not UNSET:
            field_dict["triggered_by"] = triggered_by
        if url is not UNSET:
            field_dict["url"] = url

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.create_change_event_body_metadata_type_0 import (
            CreateChangeEventBodyMetadataType0,
        )

        d = dict(src_dict)
        event_type = d.pop("event_type")

        organization_id = d.pop("organization_id")

        service_name = d.pop("service_name")

        source = d.pop("source")

        def _parse_created_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        created_at = _parse_created_at(d.pop("created_at", UNSET))

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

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

        def _parse_revision(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        revision = _parse_revision(d.pop("revision", UNSET))

        def _parse_triggered_by(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        triggered_by = _parse_triggered_by(d.pop("triggered_by", UNSET))

        def _parse_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        url = _parse_url(d.pop("url", UNSET))

        create_change_event_body = cls(
            event_type=event_type,
            organization_id=organization_id,
            service_name=service_name,
            source=source,
            created_at=created_at,
            description=description,
            metadata=metadata,
            revision=revision,
            triggered_by=triggered_by,
            url=url,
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
