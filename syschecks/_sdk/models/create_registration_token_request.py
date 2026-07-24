from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateRegistrationTokenRequest")


@_attrs_define
class CreateRegistrationTokenRequest:
    """
    Attributes:
        name (str):
        mode (str | Unset):  Default: 'private'.
        organization_id (int | None | Unset):
        geo_location_id (int | None | Unset):
        location_code (None | str | Unset):
        location_name (None | str | Unset):
        location_country (None | str | Unset):
        location_region (None | str | Unset):
        location_latitude (float | None | Unset):
        location_longitude (float | None | Unset):
    """

    name: str
    mode: str | Unset = "private"
    organization_id: int | None | Unset = UNSET
    geo_location_id: int | None | Unset = UNSET
    location_code: None | str | Unset = UNSET
    location_name: None | str | Unset = UNSET
    location_country: None | str | Unset = UNSET
    location_region: None | str | Unset = UNSET
    location_latitude: float | None | Unset = UNSET
    location_longitude: float | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        mode = self.mode

        organization_id: int | None | Unset
        if isinstance(self.organization_id, Unset):
            organization_id = UNSET
        else:
            organization_id = self.organization_id

        geo_location_id: int | None | Unset
        if isinstance(self.geo_location_id, Unset):
            geo_location_id = UNSET
        else:
            geo_location_id = self.geo_location_id

        location_code: None | str | Unset
        if isinstance(self.location_code, Unset):
            location_code = UNSET
        else:
            location_code = self.location_code

        location_name: None | str | Unset
        if isinstance(self.location_name, Unset):
            location_name = UNSET
        else:
            location_name = self.location_name

        location_country: None | str | Unset
        if isinstance(self.location_country, Unset):
            location_country = UNSET
        else:
            location_country = self.location_country

        location_region: None | str | Unset
        if isinstance(self.location_region, Unset):
            location_region = UNSET
        else:
            location_region = self.location_region

        location_latitude: float | None | Unset
        if isinstance(self.location_latitude, Unset):
            location_latitude = UNSET
        else:
            location_latitude = self.location_latitude

        location_longitude: float | None | Unset
        if isinstance(self.location_longitude, Unset):
            location_longitude = UNSET
        else:
            location_longitude = self.location_longitude

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
            }
        )
        if mode is not UNSET:
            field_dict["mode"] = mode
        if organization_id is not UNSET:
            field_dict["organization_id"] = organization_id
        if geo_location_id is not UNSET:
            field_dict["geo_location_id"] = geo_location_id
        if location_code is not UNSET:
            field_dict["location_code"] = location_code
        if location_name is not UNSET:
            field_dict["location_name"] = location_name
        if location_country is not UNSET:
            field_dict["location_country"] = location_country
        if location_region is not UNSET:
            field_dict["location_region"] = location_region
        if location_latitude is not UNSET:
            field_dict["location_latitude"] = location_latitude
        if location_longitude is not UNSET:
            field_dict["location_longitude"] = location_longitude

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        name = d.pop("name")

        mode = d.pop("mode", UNSET)

        def _parse_organization_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        organization_id = _parse_organization_id(d.pop("organization_id", UNSET))

        def _parse_geo_location_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        geo_location_id = _parse_geo_location_id(d.pop("geo_location_id", UNSET))

        def _parse_location_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        location_code = _parse_location_code(d.pop("location_code", UNSET))

        def _parse_location_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        location_name = _parse_location_name(d.pop("location_name", UNSET))

        def _parse_location_country(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        location_country = _parse_location_country(d.pop("location_country", UNSET))

        def _parse_location_region(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        location_region = _parse_location_region(d.pop("location_region", UNSET))

        def _parse_location_latitude(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        location_latitude = _parse_location_latitude(d.pop("location_latitude", UNSET))

        def _parse_location_longitude(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        location_longitude = _parse_location_longitude(
            d.pop("location_longitude", UNSET)
        )

        create_registration_token_request = cls(
            name=name,
            mode=mode,
            organization_id=organization_id,
            geo_location_id=geo_location_id,
            location_code=location_code,
            location_name=location_name,
            location_country=location_country,
            location_region=location_region,
            location_latitude=location_latitude,
            location_longitude=location_longitude,
        )

        create_registration_token_request.additional_properties = d
        return create_registration_token_request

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
