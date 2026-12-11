from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="WarRoomCreate")


@_attrs_define
class WarRoomCreate:
    """A war room is a text CHANNEL (`provider`/`url`) plus a call BRIDGE (`call_provider`/
    `call_url`). Both halves are optional individually; at least one must be present (enforced in
    the endpoint, which is where a 400 belongs). A call provider passed in `provider` is a legacy
    single-provider payload and gets normalized into the call half — see _split_halves.

        Attributes:
            incident_ref_id (int):
            incident_type (str):
            name (str):
            call_provider (None | str | Unset):
            call_url (None | str | Unset):
            provider (None | str | Unset):
            url (None | str | Unset):
    """

    incident_ref_id: int
    incident_type: str
    name: str
    call_provider: None | str | Unset = UNSET
    call_url: None | str | Unset = UNSET
    provider: None | str | Unset = UNSET
    url: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        incident_ref_id = self.incident_ref_id

        incident_type = self.incident_type

        name = self.name

        call_provider: None | str | Unset
        if isinstance(self.call_provider, Unset):
            call_provider = UNSET
        else:
            call_provider = self.call_provider

        call_url: None | str | Unset
        if isinstance(self.call_url, Unset):
            call_url = UNSET
        else:
            call_url = self.call_url

        provider: None | str | Unset
        if isinstance(self.provider, Unset):
            provider = UNSET
        else:
            provider = self.provider

        url: None | str | Unset
        if isinstance(self.url, Unset):
            url = UNSET
        else:
            url = self.url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "incident_ref_id": incident_ref_id,
                "incident_type": incident_type,
                "name": name,
            }
        )
        if call_provider is not UNSET:
            field_dict["call_provider"] = call_provider
        if call_url is not UNSET:
            field_dict["call_url"] = call_url
        if provider is not UNSET:
            field_dict["provider"] = provider
        if url is not UNSET:
            field_dict["url"] = url

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        incident_ref_id = d.pop("incident_ref_id")

        incident_type = d.pop("incident_type")

        name = d.pop("name")

        def _parse_call_provider(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        call_provider = _parse_call_provider(d.pop("call_provider", UNSET))

        def _parse_call_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        call_url = _parse_call_url(d.pop("call_url", UNSET))

        def _parse_provider(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        provider = _parse_provider(d.pop("provider", UNSET))

        def _parse_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        url = _parse_url(d.pop("url", UNSET))

        war_room_create = cls(
            incident_ref_id=incident_ref_id,
            incident_type=incident_type,
            name=name,
            call_provider=call_provider,
            call_url=call_url,
            provider=provider,
            url=url,
        )

        war_room_create.additional_properties = d
        return war_room_create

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
