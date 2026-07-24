from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="StatusPageUpdate")


@_attrs_define
class StatusPageUpdate:
    """
    Attributes:
        name (None | str | Unset):
        slug (None | str | Unset):
        description (None | str | Unset):
        is_public (bool | None | Unset):
        custom_domain (None | str | Unset):
        logo_url (None | str | Unset):
        check_ids (list[int] | None | Unset):
        is_active (bool | None | Unset):
        show_inbound_incidents (bool | None | Unset):
        inbound_min_severity (None | str | Unset):
        organization_id (int | None | Unset):
    """

    name: None | str | Unset = UNSET
    slug: None | str | Unset = UNSET
    description: None | str | Unset = UNSET
    is_public: bool | None | Unset = UNSET
    custom_domain: None | str | Unset = UNSET
    logo_url: None | str | Unset = UNSET
    check_ids: list[int] | None | Unset = UNSET
    is_active: bool | None | Unset = UNSET
    show_inbound_incidents: bool | None | Unset = UNSET
    inbound_min_severity: None | str | Unset = UNSET
    organization_id: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        slug: None | str | Unset
        if isinstance(self.slug, Unset):
            slug = UNSET
        else:
            slug = self.slug

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        is_public: bool | None | Unset
        if isinstance(self.is_public, Unset):
            is_public = UNSET
        else:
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

        check_ids: list[int] | None | Unset
        if isinstance(self.check_ids, Unset):
            check_ids = UNSET
        elif isinstance(self.check_ids, list):
            check_ids = self.check_ids

        else:
            check_ids = self.check_ids

        is_active: bool | None | Unset
        if isinstance(self.is_active, Unset):
            is_active = UNSET
        else:
            is_active = self.is_active

        show_inbound_incidents: bool | None | Unset
        if isinstance(self.show_inbound_incidents, Unset):
            show_inbound_incidents = UNSET
        else:
            show_inbound_incidents = self.show_inbound_incidents

        inbound_min_severity: None | str | Unset
        if isinstance(self.inbound_min_severity, Unset):
            inbound_min_severity = UNSET
        else:
            inbound_min_severity = self.inbound_min_severity

        organization_id: int | None | Unset
        if isinstance(self.organization_id, Unset):
            organization_id = UNSET
        else:
            organization_id = self.organization_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if slug is not UNSET:
            field_dict["slug"] = slug
        if description is not UNSET:
            field_dict["description"] = description
        if is_public is not UNSET:
            field_dict["is_public"] = is_public
        if custom_domain is not UNSET:
            field_dict["custom_domain"] = custom_domain
        if logo_url is not UNSET:
            field_dict["logo_url"] = logo_url
        if check_ids is not UNSET:
            field_dict["check_ids"] = check_ids
        if is_active is not UNSET:
            field_dict["is_active"] = is_active
        if show_inbound_incidents is not UNSET:
            field_dict["show_inbound_incidents"] = show_inbound_incidents
        if inbound_min_severity is not UNSET:
            field_dict["inbound_min_severity"] = inbound_min_severity
        if organization_id is not UNSET:
            field_dict["organization_id"] = organization_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_slug(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        slug = _parse_slug(d.pop("slug", UNSET))

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_is_public(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_public = _parse_is_public(d.pop("is_public", UNSET))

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

        def _parse_check_ids(data: object) -> list[int] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                check_ids_type_0 = cast(list[int], data)

                return check_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int] | None | Unset, data)

        check_ids = _parse_check_ids(d.pop("check_ids", UNSET))

        def _parse_is_active(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_active = _parse_is_active(d.pop("is_active", UNSET))

        def _parse_show_inbound_incidents(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        show_inbound_incidents = _parse_show_inbound_incidents(
            d.pop("show_inbound_incidents", UNSET)
        )

        def _parse_inbound_min_severity(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        inbound_min_severity = _parse_inbound_min_severity(
            d.pop("inbound_min_severity", UNSET)
        )

        def _parse_organization_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        organization_id = _parse_organization_id(d.pop("organization_id", UNSET))

        status_page_update = cls(
            name=name,
            slug=slug,
            description=description,
            is_public=is_public,
            custom_domain=custom_domain,
            logo_url=logo_url,
            check_ids=check_ids,
            is_active=is_active,
            show_inbound_incidents=show_inbound_incidents,
            inbound_min_severity=inbound_min_severity,
            organization_id=organization_id,
        )

        status_page_update.additional_properties = d
        return status_page_update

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
