from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="SuppressionRuleUpdate")


@_attrs_define
class SuppressionRuleUpdate:
    """
    Attributes:
        name (str):
        field (str):
        operator (str):
        value (str):
        is_active (bool | Unset):  Default: True.
    """

    name: str
    field: str
    operator: str
    value: str
    is_active: bool | Unset = True
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        field = self.field

        operator = self.operator

        value = self.value

        is_active = self.is_active

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "field": field,
                "operator": operator,
                "value": value,
            }
        )
        if is_active is not UNSET:
            field_dict["is_active"] = is_active

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        name = d.pop("name")

        field = d.pop("field")

        operator = d.pop("operator")

        value = d.pop("value")

        is_active = d.pop("is_active", UNSET)

        suppression_rule_update = cls(
            name=name,
            field=field,
            operator=operator,
            value=value,
            is_active=is_active,
        )

        suppression_rule_update.additional_properties = d
        return suppression_rule_update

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
