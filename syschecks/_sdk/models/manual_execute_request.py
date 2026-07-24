from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

T = TypeVar("T", bound="ManualExecuteRequest")


@_attrs_define
class ManualExecuteRequest:
    """
    Attributes:
        incident_type (str):
        incident_ref_id (int):
    """

    incident_type: str
    incident_ref_id: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        incident_type = self.incident_type

        incident_ref_id = self.incident_ref_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "incident_type": incident_type,
                "incident_ref_id": incident_ref_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        incident_type = d.pop("incident_type")

        incident_ref_id = d.pop("incident_ref_id")

        manual_execute_request = cls(
            incident_type=incident_type,
            incident_ref_id=incident_ref_id,
        )

        manual_execute_request.additional_properties = d
        return manual_execute_request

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
