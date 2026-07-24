from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse
from typing_extensions import Self

T = TypeVar("T", bound="ContactMethodResponse")


@_attrs_define
class ContactMethodResponse:
    """
    Attributes:
        id (int):
        kind (str):
        value (None | str):
        label (None | str):
        verified (bool):
        enabled (bool):
        created_at (datetime.datetime):
    """

    id: int
    kind: str
    value: None | str
    label: None | str
    verified: bool
    enabled: bool
    created_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        kind = self.kind

        value: None | str
        value = self.value

        label: None | str
        label = self.label

        verified = self.verified

        enabled = self.enabled

        created_at = self.created_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "kind": kind,
                "value": value,
                "label": label,
                "verified": verified,
                "enabled": enabled,
                "created_at": created_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        kind = d.pop("kind")

        def _parse_value(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        value = _parse_value(d.pop("value"))

        def _parse_label(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        label = _parse_label(d.pop("label"))

        verified = d.pop("verified")

        enabled = d.pop("enabled")

        created_at = isoparse(d.pop("created_at"))

        contact_method_response = cls(
            id=id,
            kind=kind,
            value=value,
            label=label,
            verified=verified,
            enabled=enabled,
            created_at=created_at,
        )

        contact_method_response.additional_properties = d
        return contact_method_response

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
