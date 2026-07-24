from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="CheckPreferencesUpdate")


@_attrs_define
class CheckPreferencesUpdate:
    """
    Attributes:
        histogram_locations (list[str] | Unset):
        default_histogram_location (None | str | Unset):
    """

    histogram_locations: list[str] | Unset = UNSET
    default_histogram_location: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        histogram_locations: list[str] | Unset = UNSET
        if not isinstance(self.histogram_locations, Unset):
            histogram_locations = self.histogram_locations

        default_histogram_location: None | str | Unset
        if isinstance(self.default_histogram_location, Unset):
            default_histogram_location = UNSET
        else:
            default_histogram_location = self.default_histogram_location

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if histogram_locations is not UNSET:
            field_dict["histogram_locations"] = histogram_locations
        if default_histogram_location is not UNSET:
            field_dict["default_histogram_location"] = default_histogram_location

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        histogram_locations = cast(list[str], d.pop("histogram_locations", UNSET))

        def _parse_default_histogram_location(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        default_histogram_location = _parse_default_histogram_location(
            d.pop("default_histogram_location", UNSET)
        )

        check_preferences_update = cls(
            histogram_locations=histogram_locations,
            default_histogram_location=default_histogram_location,
        )

        check_preferences_update.additional_properties = d
        return check_preferences_update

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
