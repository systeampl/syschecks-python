from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.early_warnings_response_early_warnings_item import (
        EarlyWarningsResponseEarlyWarningsItem,
    )


T = TypeVar("T", bound="EarlyWarningsResponse")


@_attrs_define
class EarlyWarningsResponse:
    """
    Attributes:
        early_warnings (list[EarlyWarningsResponseEarlyWarningsItem] | Unset):
    """

    early_warnings: list[EarlyWarningsResponseEarlyWarningsItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        early_warnings: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.early_warnings, Unset):
            early_warnings = []
            for early_warnings_item_data in self.early_warnings:
                early_warnings_item = early_warnings_item_data.to_dict()
                early_warnings.append(early_warnings_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if early_warnings is not UNSET:
            field_dict["early_warnings"] = early_warnings

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.early_warnings_response_early_warnings_item import (
            EarlyWarningsResponseEarlyWarningsItem,
        )

        d = dict(src_dict)
        _early_warnings = d.pop("early_warnings", UNSET)
        early_warnings: list[EarlyWarningsResponseEarlyWarningsItem] | Unset = UNSET
        if _early_warnings is not UNSET:
            early_warnings = []
            for early_warnings_item_data in _early_warnings:
                early_warnings_item = EarlyWarningsResponseEarlyWarningsItem.from_dict(
                    early_warnings_item_data
                )

                early_warnings.append(early_warnings_item)

        early_warnings_response = cls(
            early_warnings=early_warnings,
        )

        early_warnings_response.additional_properties = d
        return early_warnings_response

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
