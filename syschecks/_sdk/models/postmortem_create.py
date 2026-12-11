from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="PostmortemCreate")


@_attrs_define
class PostmortemCreate:
    """
    Attributes:
        incident_ref_id (int):
        incident_type (str):
        title (str):
        auto_generate (bool | Unset):  Default: False.
    """

    incident_ref_id: int
    incident_type: str
    title: str
    auto_generate: bool | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        incident_ref_id = self.incident_ref_id

        incident_type = self.incident_type

        title = self.title

        auto_generate = self.auto_generate

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "incident_ref_id": incident_ref_id,
                "incident_type": incident_type,
                "title": title,
            }
        )
        if auto_generate is not UNSET:
            field_dict["auto_generate"] = auto_generate

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        incident_ref_id = d.pop("incident_ref_id")

        incident_type = d.pop("incident_type")

        title = d.pop("title")

        auto_generate = d.pop("auto_generate", UNSET)

        postmortem_create = cls(
            incident_ref_id=incident_ref_id,
            incident_type=incident_type,
            title=title,
            auto_generate=auto_generate,
        )

        postmortem_create.additional_properties = d
        return postmortem_create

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
