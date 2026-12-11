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
        default_histogram_location (None | str | Unset):
        histogram_locations (list[str] | Unset):
    """

    default_histogram_location: None | str | Unset = UNSET
    histogram_locations: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        default_histogram_location: None | str | Unset
        if isinstance(self.default_histogram_location, Unset):
            default_histogram_location = UNSET
        else:
            default_histogram_location = self.default_histogram_location

        histogram_locations: list[str] | Unset = UNSET
        if not isinstance(self.histogram_locations, Unset):
            histogram_locations = self.histogram_locations

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if default_histogram_location is not UNSET:
            field_dict["default_histogram_location"] = default_histogram_location
        if histogram_locations is not UNSET:
            field_dict["histogram_locations"] = histogram_locations

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_default_histogram_location(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        default_histogram_location = _parse_default_histogram_location(
            d.pop("default_histogram_location", UNSET)
        )

        histogram_locations = cast(list[str], d.pop("histogram_locations", UNSET))

        check_preferences_update = cls(
            default_histogram_location=default_histogram_location,
            histogram_locations=histogram_locations,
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
