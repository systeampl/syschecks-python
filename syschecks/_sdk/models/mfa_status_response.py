from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="MFAStatusResponse")


@_attrs_define
class MFAStatusResponse:
    """Response with current MFA status.

    Attributes:
        is_enabled (bool):
        enabled_at (None | str | Unset):
        backup_codes_remaining (int | Unset):  Default: 0.
    """

    is_enabled: bool
    enabled_at: None | str | Unset = UNSET
    backup_codes_remaining: int | Unset = 0
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        is_enabled = self.is_enabled

        enabled_at: None | str | Unset
        if isinstance(self.enabled_at, Unset):
            enabled_at = UNSET
        else:
            enabled_at = self.enabled_at

        backup_codes_remaining = self.backup_codes_remaining

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "is_enabled": is_enabled,
            }
        )
        if enabled_at is not UNSET:
            field_dict["enabled_at"] = enabled_at
        if backup_codes_remaining is not UNSET:
            field_dict["backup_codes_remaining"] = backup_codes_remaining

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        is_enabled = d.pop("is_enabled")

        def _parse_enabled_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        enabled_at = _parse_enabled_at(d.pop("enabled_at", UNSET))

        backup_codes_remaining = d.pop("backup_codes_remaining", UNSET)

        mfa_status_response = cls(
            is_enabled=is_enabled,
            enabled_at=enabled_at,
            backup_codes_remaining=backup_codes_remaining,
        )

        mfa_status_response.additional_properties = d
        return mfa_status_response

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
