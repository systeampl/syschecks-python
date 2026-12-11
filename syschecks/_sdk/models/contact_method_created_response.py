from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="ContactMethodCreatedResponse")


@_attrs_define
class ContactMethodCreatedResponse:
    """
    Attributes:
        created_at (str):
        enabled (bool):
        id (int):
        kind (str):
        label (None | str):
        value (None | str):
        verified (bool):
        verification_sent (bool | None | Unset):
    """

    created_at: str
    enabled: bool
    id: int
    kind: str
    label: None | str
    value: None | str
    verified: bool
    verification_sent: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        created_at = self.created_at

        enabled = self.enabled

        id = self.id

        kind = self.kind

        label: None | str
        label = self.label

        value: None | str
        value = self.value

        verified = self.verified

        verification_sent: bool | None | Unset
        if isinstance(self.verification_sent, Unset):
            verification_sent = UNSET
        else:
            verification_sent = self.verification_sent

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "created_at": created_at,
                "enabled": enabled,
                "id": id,
                "kind": kind,
                "label": label,
                "value": value,
                "verified": verified,
            }
        )
        if verification_sent is not UNSET:
            field_dict["verification_sent"] = verification_sent

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        created_at = d.pop("created_at")

        enabled = d.pop("enabled")

        id = d.pop("id")

        kind = d.pop("kind")

        def _parse_label(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        label = _parse_label(d.pop("label"))

        def _parse_value(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        value = _parse_value(d.pop("value"))

        verified = d.pop("verified")

        def _parse_verification_sent(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        verification_sent = _parse_verification_sent(d.pop("verification_sent", UNSET))

        contact_method_created_response = cls(
            created_at=created_at,
            enabled=enabled,
            id=id,
            kind=kind,
            label=label,
            value=value,
            verified=verified,
            verification_sent=verification_sent,
        )

        contact_method_created_response.additional_properties = d
        return contact_method_created_response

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
