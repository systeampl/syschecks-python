from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="StatusPageResponse")


@_attrs_define
class StatusPageResponse:
    """
    Attributes:
        id (int):
        name (str):
        slug (str):
        description (None | str):
        is_public (bool):
        is_active (bool):
        custom_domain (None | str):
        logo_url (None | str):
        check_ids (list[int]):
        user_id (int):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        custom_domain_verified (bool | Unset):  Default: False.
        custom_domain_verified_at (datetime.datetime | None | Unset):
        organization_id (int | None | Unset):
        show_inbound_incidents (bool | Unset):  Default: False.
        inbound_min_severity (str | Unset):  Default: 'critical'.
    """

    id: int
    name: str
    slug: str
    description: None | str
    is_public: bool
    is_active: bool
    custom_domain: None | str
    logo_url: None | str
    check_ids: list[int]
    user_id: int
    created_at: datetime.datetime
    updated_at: datetime.datetime
    custom_domain_verified: bool | Unset = False
    custom_domain_verified_at: datetime.datetime | None | Unset = UNSET
    organization_id: int | None | Unset = UNSET
    show_inbound_incidents: bool | Unset = False
    inbound_min_severity: str | Unset = "critical"
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        slug = self.slug

        description: None | str
        description = self.description

        is_public = self.is_public

        is_active = self.is_active

        custom_domain: None | str
        custom_domain = self.custom_domain

        logo_url: None | str
        logo_url = self.logo_url

        check_ids = self.check_ids

        user_id = self.user_id

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        custom_domain_verified = self.custom_domain_verified

        custom_domain_verified_at: None | str | Unset
        if isinstance(self.custom_domain_verified_at, Unset):
            custom_domain_verified_at = UNSET
        elif isinstance(self.custom_domain_verified_at, datetime.datetime):
            custom_domain_verified_at = self.custom_domain_verified_at.isoformat()
        else:
            custom_domain_verified_at = self.custom_domain_verified_at

        organization_id: int | None | Unset
        if isinstance(self.organization_id, Unset):
            organization_id = UNSET
        else:
            organization_id = self.organization_id

        show_inbound_incidents = self.show_inbound_incidents

        inbound_min_severity = self.inbound_min_severity

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "slug": slug,
                "description": description,
                "is_public": is_public,
                "is_active": is_active,
                "custom_domain": custom_domain,
                "logo_url": logo_url,
                "check_ids": check_ids,
                "user_id": user_id,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if custom_domain_verified is not UNSET:
            field_dict["custom_domain_verified"] = custom_domain_verified
        if custom_domain_verified_at is not UNSET:
            field_dict["custom_domain_verified_at"] = custom_domain_verified_at
        if organization_id is not UNSET:
            field_dict["organization_id"] = organization_id
        if show_inbound_incidents is not UNSET:
            field_dict["show_inbound_incidents"] = show_inbound_incidents
        if inbound_min_severity is not UNSET:
            field_dict["inbound_min_severity"] = inbound_min_severity

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        slug = d.pop("slug")

        def _parse_description(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        description = _parse_description(d.pop("description"))

        is_public = d.pop("is_public")

        is_active = d.pop("is_active")

        def _parse_custom_domain(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        custom_domain = _parse_custom_domain(d.pop("custom_domain"))

        def _parse_logo_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        logo_url = _parse_logo_url(d.pop("logo_url"))

        check_ids = cast(list[int], d.pop("check_ids"))

        user_id = d.pop("user_id")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        custom_domain_verified = d.pop("custom_domain_verified", UNSET)

        def _parse_custom_domain_verified_at(
            data: object,
        ) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                custom_domain_verified_at_type_0 = datetime.datetime.fromisoformat(data)

                return custom_domain_verified_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        custom_domain_verified_at = _parse_custom_domain_verified_at(
            d.pop("custom_domain_verified_at", UNSET)
        )

        def _parse_organization_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        organization_id = _parse_organization_id(d.pop("organization_id", UNSET))

        show_inbound_incidents = d.pop("show_inbound_incidents", UNSET)

        inbound_min_severity = d.pop("inbound_min_severity", UNSET)

        status_page_response = cls(
            id=id,
            name=name,
            slug=slug,
            description=description,
            is_public=is_public,
            is_active=is_active,
            custom_domain=custom_domain,
            logo_url=logo_url,
            check_ids=check_ids,
            user_id=user_id,
            created_at=created_at,
            updated_at=updated_at,
            custom_domain_verified=custom_domain_verified,
            custom_domain_verified_at=custom_domain_verified_at,
            organization_id=organization_id,
            show_inbound_incidents=show_inbound_incidents,
            inbound_min_severity=inbound_min_severity,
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
