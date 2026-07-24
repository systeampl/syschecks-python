from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar(
    "T", bound="BodyAddCheckProviderDependencyApiChecksCheckIdProviderDependenciesPost"
)


@_attrs_define
class BodyAddCheckProviderDependencyApiChecksCheckIdProviderDependenciesPost:
    """
    Attributes:
        provider_key (str):
        notes (None | str | Unset):
    """

    provider_key: str
    notes: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        provider_key = self.provider_key

        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "provider_key": provider_key,
            }
        )
        if notes is not UNSET:
            field_dict["notes"] = notes

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        provider_key = d.pop("provider_key")

        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))

        body_add_check_provider_dependency_api_checks_check_id_provider_dependencies_post = cls(
            provider_key=provider_key,
            notes=notes,
        )

        body_add_check_provider_dependency_api_checks_check_id_provider_dependencies_post.additional_properties = d
        return body_add_check_provider_dependency_api_checks_check_id_provider_dependencies_post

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
