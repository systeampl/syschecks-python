from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="ReportResponse")


@_attrs_define
class ReportResponse:
    """
    Attributes:
        format_ (str):
        period (str):
        scope (str):
        status (str):
        uuid (str):
        created_at (None | str | Unset):
        expires_at (None | str | Unset):
        file_size_bytes (int | None | Unset):
        scope_name (None | str | Unset):
    """

    format_: str
    period: str
    scope: str
    status: str
    uuid: str
    created_at: None | str | Unset = UNSET
    expires_at: None | str | Unset = UNSET
    file_size_bytes: int | None | Unset = UNSET
    scope_name: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        format_ = self.format_

        period = self.period

        scope = self.scope

        status = self.status

        uuid = self.uuid

        created_at: None | str | Unset
        if isinstance(self.created_at, Unset):
            created_at = UNSET
        else:
            created_at = self.created_at

        expires_at: None | str | Unset
        if isinstance(self.expires_at, Unset):
            expires_at = UNSET
        else:
            expires_at = self.expires_at

        file_size_bytes: int | None | Unset
        if isinstance(self.file_size_bytes, Unset):
            file_size_bytes = UNSET
        else:
            file_size_bytes = self.file_size_bytes

        scope_name: None | str | Unset
        if isinstance(self.scope_name, Unset):
            scope_name = UNSET
        else:
            scope_name = self.scope_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "format": format_,
                "period": period,
                "scope": scope,
                "status": status,
                "uuid": uuid,
            }
        )
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if expires_at is not UNSET:
            field_dict["expires_at"] = expires_at
        if file_size_bytes is not UNSET:
            field_dict["file_size_bytes"] = file_size_bytes
        if scope_name is not UNSET:
            field_dict["scope_name"] = scope_name

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        format_ = d.pop("format")

        period = d.pop("period")

        scope = d.pop("scope")

        status = d.pop("status")

        uuid = d.pop("uuid")

        def _parse_created_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        created_at = _parse_created_at(d.pop("created_at", UNSET))

        def _parse_expires_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        expires_at = _parse_expires_at(d.pop("expires_at", UNSET))

        def _parse_file_size_bytes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        file_size_bytes = _parse_file_size_bytes(d.pop("file_size_bytes", UNSET))

        def _parse_scope_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        scope_name = _parse_scope_name(d.pop("scope_name", UNSET))

        report_response = cls(
            format_=format_,
            period=period,
            scope=scope,
            status=status,
            uuid=uuid,
            created_at=created_at,
            expires_at=expires_at,
            file_size_bytes=file_size_bytes,
            scope_name=scope_name,
        )

        report_response.additional_properties = d
        return report_response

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
