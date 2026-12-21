from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.report_generate_request_period import ReportGenerateRequestPeriod
from ..types import UNSET, Unset

T = TypeVar("T", bound="ReportGenerateRequest")


@_attrs_define
class ReportGenerateRequest:
    """
    Attributes:
        scope (str):
        scope_id (int):
        format_ (str | Unset):  Default: 'pdf'.
        period (ReportGenerateRequestPeriod | Unset):  Default: ReportGenerateRequestPeriod.VALUE_2.
        scope_check_ids (list[int] | None | Unset):
        sections (list[str] | None | Unset):
        timezone (None | str | Unset):  Default: 'UTC'.
    """

    scope: str
    scope_id: int
    format_: str | Unset = "pdf"
    period: ReportGenerateRequestPeriod | Unset = ReportGenerateRequestPeriod.VALUE_2
    scope_check_ids: list[int] | None | Unset = UNSET
    sections: list[str] | None | Unset = UNSET
    timezone: None | str | Unset = "UTC"
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        scope = self.scope

        scope_id = self.scope_id

        format_ = self.format_

        period: str | Unset = UNSET
        if not isinstance(self.period, Unset):
            period = self.period.value

        scope_check_ids: list[int] | None | Unset
        if isinstance(self.scope_check_ids, Unset):
            scope_check_ids = UNSET
        elif isinstance(self.scope_check_ids, list):
            scope_check_ids = self.scope_check_ids

        else:
            scope_check_ids = self.scope_check_ids

        sections: list[str] | None | Unset
        if isinstance(self.sections, Unset):
            sections = UNSET
        elif isinstance(self.sections, list):
            sections = self.sections

        else:
            sections = self.sections

        timezone: None | str | Unset
        if isinstance(self.timezone, Unset):
            timezone = UNSET
        else:
            timezone = self.timezone

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "scope": scope,
                "scope_id": scope_id,
            }
        )
        if format_ is not UNSET:
            field_dict["format"] = format_
        if period is not UNSET:
            field_dict["period"] = period
        if scope_check_ids is not UNSET:
            field_dict["scope_check_ids"] = scope_check_ids
        if sections is not UNSET:
            field_dict["sections"] = sections
        if timezone is not UNSET:
            field_dict["timezone"] = timezone

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        scope = d.pop("scope")

        scope_id = d.pop("scope_id")

        format_ = d.pop("format", UNSET)

        _period = d.pop("period", UNSET)
        period: ReportGenerateRequestPeriod | Unset
        if isinstance(_period, Unset):
            period = UNSET
        else:
            period = ReportGenerateRequestPeriod(_period)

        def _parse_scope_check_ids(data: object) -> list[int] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                scope_check_ids_type_0 = cast(list[int], data)

                return scope_check_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int] | None | Unset, data)

        scope_check_ids = _parse_scope_check_ids(d.pop("scope_check_ids", UNSET))

        def _parse_sections(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                sections_type_0 = cast(list[str], data)

                return sections_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        sections = _parse_sections(d.pop("sections", UNSET))

        def _parse_timezone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        timezone = _parse_timezone(d.pop("timezone", UNSET))

        report_generate_request = cls(
            scope=scope,
            scope_id=scope_id,
            format_=format_,
            period=period,
            scope_check_ids=scope_check_ids,
            sections=sections,
            timezone=timezone,
        )

        report_generate_request.additional_properties = d
        return report_generate_request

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
