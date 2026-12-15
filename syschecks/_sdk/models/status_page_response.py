from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="StatusPageResponse")


@_attrs_define
class StatusPageResponse:
    """
    Attributes:
        check_ids (list[int]):
        created_at (str):
        custom_domain (None | str):
        description (None | str):
        id (int):
        is_active (bool):
        is_public (bool):
        logo_url (None | str):
        name (str):
        slug (str):
        updated_at (str):
        user_id (int):
        accent_color (None | str | Unset):
        custom_domain_verified (bool | Unset):  Default: False.
        custom_domain_verified_at (None | str | Unset):
        custom_domain_warning (None | str | Unset):
        inbound_integration_ids (list[int] | Unset):
        inbound_min_severity (str | Unset):  Default: 'critical'.
        organization_id (int | None | Unset):
        show_inbound_incidents (bool | Unset):  Default: False.
        support_label (None | str | Unset):
        support_url (None | str | Unset):
        theme (None | str | Unset):
    """

    check_ids: list[int]
    created_at: str
    custom_domain: None | str
    description: None | str
    id: int
    is_active: bool
    is_public: bool
    logo_url: None | str
    name: str
    slug: str
    updated_at: str
    user_id: int
    accent_color: None | str | Unset = UNSET
    custom_domain_verified: bool | Unset = False
    custom_domain_verified_at: None | str | Unset = UNSET
    custom_domain_warning: None | str | Unset = UNSET
    inbound_integration_ids: list[int] | Unset = UNSET
    inbound_min_severity: str | Unset = "critical"
    organization_id: int | None | Unset = UNSET
    show_inbound_incidents: bool | Unset = False
    support_label: None | str | Unset = UNSET
    support_url: None | str | Unset = UNSET
    theme: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        check_ids = self.check_ids

        created_at = self.created_at

        custom_domain: None | str
        custom_domain = self.custom_domain

        description: None | str
        description = self.description

        id = self.id

        is_active = self.is_active

        is_public = self.is_public

        logo_url: None | str
        logo_url = self.logo_url

        name = self.name

        slug = self.slug

        updated_at = self.updated_at

        user_id = self.user_id

        accent_color: None | str | Unset
        if isinstance(self.accent_color, Unset):
            accent_color = UNSET
        else:
            accent_color = self.accent_color

        custom_domain_verified = self.custom_domain_verified

        custom_domain_verified_at: None | str | Unset
        if isinstance(self.custom_domain_verified_at, Unset):
            custom_domain_verified_at = UNSET
        else:
            custom_domain_verified_at = self.custom_domain_verified_at

        custom_domain_warning: None | str | Unset
        if isinstance(self.custom_domain_warning, Unset):
            custom_domain_warning = UNSET
        else:
            custom_domain_warning = self.custom_domain_warning

        inbound_integration_ids: list[int] | Unset = UNSET
        if not isinstance(self.inbound_integration_ids, Unset):
            inbound_integration_ids = self.inbound_integration_ids

        inbound_min_severity = self.inbound_min_severity

        organization_id: int | None | Unset
        if isinstance(self.organization_id, Unset):
            organization_id = UNSET
        else:
            organization_id = self.organization_id

        show_inbound_incidents = self.show_inbound_incidents

        support_label: None | str | Unset
        if isinstance(self.support_label, Unset):
            support_label = UNSET
        else:
            support_label = self.support_label

        support_url: None | str | Unset
        if isinstance(self.support_url, Unset):
            support_url = UNSET
        else:
            support_url = self.support_url

        theme: None | str | Unset
        if isinstance(self.theme, Unset):
            theme = UNSET
        else:
            theme = self.theme

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "check_ids": check_ids,
                "created_at": created_at,
                "custom_domain": custom_domain,
                "description": description,
                "id": id,
                "is_active": is_active,
                "is_public": is_public,
                "logo_url": logo_url,
                "name": name,
                "slug": slug,
                "updated_at": updated_at,
                "user_id": user_id,
            }
        )
        if accent_color is not UNSET:
            field_dict["accent_color"] = accent_color
        if custom_domain_verified is not UNSET:
            field_dict["custom_domain_verified"] = custom_domain_verified
        if custom_domain_verified_at is not UNSET:
            field_dict["custom_domain_verified_at"] = custom_domain_verified_at
        if custom_domain_warning is not UNSET:
            field_dict["custom_domain_warning"] = custom_domain_warning
        if inbound_integration_ids is not UNSET:
            field_dict["inbound_integration_ids"] = inbound_integration_ids
        if inbound_min_severity is not UNSET:
            field_dict["inbound_min_severity"] = inbound_min_severity
        if organization_id is not UNSET:
            field_dict["organization_id"] = organization_id
        if show_inbound_incidents is not UNSET:
            field_dict["show_inbound_incidents"] = show_inbound_incidents
        if support_label is not UNSET:
            field_dict["support_label"] = support_label
        if support_url is not UNSET:
            field_dict["support_url"] = support_url
        if theme is not UNSET:
            field_dict["theme"] = theme

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        check_ids = cast(list[int], d.pop("check_ids"))

        created_at = d.pop("created_at")

        def _parse_custom_domain(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        custom_domain = _parse_custom_domain(d.pop("custom_domain"))

        def _parse_description(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        description = _parse_description(d.pop("description"))

        id = d.pop("id")

        is_active = d.pop("is_active")

        is_public = d.pop("is_public")

        def _parse_logo_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        logo_url = _parse_logo_url(d.pop("logo_url"))

        name = d.pop("name")

        slug = d.pop("slug")

        updated_at = d.pop("updated_at")

        user_id = d.pop("user_id")

        def _parse_accent_color(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        accent_color = _parse_accent_color(d.pop("accent_color", UNSET))

        custom_domain_verified = d.pop("custom_domain_verified", UNSET)

        def _parse_custom_domain_verified_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        custom_domain_verified_at = _parse_custom_domain_verified_at(
            d.pop("custom_domain_verified_at", UNSET)
        )

        def _parse_custom_domain_warning(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        custom_domain_warning = _parse_custom_domain_warning(
            d.pop("custom_domain_warning", UNSET)
        )

        inbound_integration_ids = cast(
            list[int], d.pop("inbound_integration_ids", UNSET)
        )

        inbound_min_severity = d.pop("inbound_min_severity", UNSET)

        def _parse_organization_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        organization_id = _parse_organization_id(d.pop("organization_id", UNSET))

        show_inbound_incidents = d.pop("show_inbound_incidents", UNSET)

        def _parse_support_label(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        support_label = _parse_support_label(d.pop("support_label", UNSET))

        def _parse_support_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        support_url = _parse_support_url(d.pop("support_url", UNSET))

        def _parse_theme(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        theme = _parse_theme(d.pop("theme", UNSET))

        status_page_response = cls(
            check_ids=check_ids,
            created_at=created_at,
            custom_domain=custom_domain,
            description=description,
            id=id,
            is_active=is_active,
            is_public=is_public,
            logo_url=logo_url,
            name=name,
            slug=slug,
            updated_at=updated_at,
            user_id=user_id,
            accent_color=accent_color,
            custom_domain_verified=custom_domain_verified,
            custom_domain_verified_at=custom_domain_verified_at,
            custom_domain_warning=custom_domain_warning,
            inbound_integration_ids=inbound_integration_ids,
            inbound_min_severity=inbound_min_severity,
            organization_id=organization_id,
            show_inbound_incidents=show_inbound_incidents,
            support_label=support_label,
            support_url=support_url,
            theme=theme,
        )

        status_page_response.additional_properties = d
        return status_page_response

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
