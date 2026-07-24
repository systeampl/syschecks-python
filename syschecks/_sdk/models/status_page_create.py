from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="StatusPageCreate")


@_attrs_define
class StatusPageCreate:
    """
    Attributes:
        name (str):
        slug (str):
        check_ids (list[int]):
        description (None | str | Unset):
        is_public (bool | Unset):  Default: True.
        custom_domain (None | str | Unset):
        logo_url (None | str | Unset):
        show_inbound_incidents (bool | Unset):  Default: False.
        inbound_min_severity (str | Unset):  Default: 'critical'.
    """

    name: str
    slug: str
    check_ids: list[int]
    description: None | str | Unset = UNSET
    is_public: bool | Unset = True
    custom_domain: None | str | Unset = UNSET
    logo_url: None | str | Unset = UNSET
    show_inbound_incidents: bool | Unset = False
    inbound_min_severity: str | Unset = "critical"
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        slug = self.slug

        check_ids = self.check_ids

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        is_public = self.is_public

        custom_domain: None | str | Unset
        if isinstance(self.custom_domain, Unset):
            custom_domain = UNSET
        else:
            custom_domain = self.custom_domain

        logo_url: None | str | Unset
        if isinstance(self.logo_url, Unset):
            logo_url = UNSET
        else:
            logo_url = self.logo_url

        show_inbound_incidents = self.show_inbound_incidents

        inbound_min_severity = self.inbound_min_severity

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "slug": slug,
                "check_ids": check_ids,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if is_public is not UNSET:
            field_dict["is_public"] = is_public
        if custom_domain is not UNSET:
            field_dict["custom_domain"] = custom_domain
        if logo_url is not UNSET:
            field_dict["logo_url"] = logo_url
        if show_inbound_incidents is not UNSET:
            field_dict["show_inbound_incidents"] = show_inbound_incidents
        if inbound_min_severity is not UNSET:
            field_dict["inbound_min_severity"] = inbound_min_severity

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        name = d.pop("name")

        slug = d.pop("slug")

        check_ids = cast(list[int], d.pop("check_ids"))

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        is_public = d.pop("is_public", UNSET)

        def _parse_custom_domain(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        custom_domain = _parse_custom_domain(d.pop("custom_domain", UNSET))

        def _parse_logo_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        logo_url = _parse_logo_url(d.pop("logo_url", UNSET))

        show_inbound_incidents = d.pop("show_inbound_incidents", UNSET)

        inbound_min_severity = d.pop("inbound_min_severity", UNSET)

        status_page_create = cls(
            name=name,
            slug=slug,
            check_ids=check_ids,
            description=description,
            is_public=is_public,
            custom_domain=custom_domain,
            logo_url=logo_url,
            show_inbound_incidents=show_inbound_incidents,
            inbound_min_severity=inbound_min_severity,
        )

        status_page_create.additional_properties = d
        return status_page_create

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
