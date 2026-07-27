from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.sso_provider_type import SSOProviderType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.sso_provider_admin_response_attribute_mapping import (
        SSOProviderAdminResponseAttributeMapping,
    )


T = TypeVar("T", bound="SSOProviderAdminResponse")


@_attrs_define
class SSOProviderAdminResponse:
    """Full SSO provider info for admins (still no client_secret).

    Attributes:
        id (int):
        type_ (SSOProviderType):
        name (str):
        slug (str):
        is_enabled (bool):
        created_at (datetime.datetime):
        organization_id (int | None | Unset):
        client_id (None | str | Unset):
        authorize_url (None | str | Unset):
        token_url (None | str | Unset):
        userinfo_url (None | str | Unset):
        scopes (str | Unset):  Default: ''.
        saml_idp_entity_id (None | str | Unset):
        saml_idp_sso_url (None | str | Unset):
        saml_idp_slo_url (None | str | Unset):
        discovery_url (None | str | Unset):
        attribute_mapping (SSOProviderAdminResponseAttributeMapping | Unset):
        auto_create_users (bool | Unset):  Default: False.
        allowed_domains (list[str] | Unset):
        updated_at (datetime.datetime | None | Unset):
    """

    id: int
    type_: SSOProviderType
    name: str
    slug: str
    is_enabled: bool
    created_at: datetime.datetime
    organization_id: int | None | Unset = UNSET
    client_id: None | str | Unset = UNSET
    authorize_url: None | str | Unset = UNSET
    token_url: None | str | Unset = UNSET
    userinfo_url: None | str | Unset = UNSET
    scopes: str | Unset = ""
    saml_idp_entity_id: None | str | Unset = UNSET
    saml_idp_sso_url: None | str | Unset = UNSET
    saml_idp_slo_url: None | str | Unset = UNSET
    discovery_url: None | str | Unset = UNSET
    attribute_mapping: SSOProviderAdminResponseAttributeMapping | Unset = UNSET
    auto_create_users: bool | Unset = False
    allowed_domains: list[str] | Unset = UNSET
    updated_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        type_ = self.type_.value

        name = self.name

        slug = self.slug

        is_enabled = self.is_enabled

        created_at = self.created_at.isoformat()

        organization_id: int | None | Unset
        if isinstance(self.organization_id, Unset):
            organization_id = UNSET
        else:
            organization_id = self.organization_id

        client_id: None | str | Unset
        if isinstance(self.client_id, Unset):
            client_id = UNSET
        else:
            client_id = self.client_id

        authorize_url: None | str | Unset
        if isinstance(self.authorize_url, Unset):
            authorize_url = UNSET
        else:
            authorize_url = self.authorize_url

        token_url: None | str | Unset
        if isinstance(self.token_url, Unset):
            token_url = UNSET
        else:
            token_url = self.token_url

        userinfo_url: None | str | Unset
        if isinstance(self.userinfo_url, Unset):
            userinfo_url = UNSET
        else:
            userinfo_url = self.userinfo_url

        scopes = self.scopes

        saml_idp_entity_id: None | str | Unset
        if isinstance(self.saml_idp_entity_id, Unset):
            saml_idp_entity_id = UNSET
        else:
            saml_idp_entity_id = self.saml_idp_entity_id

        saml_idp_sso_url: None | str | Unset
        if isinstance(self.saml_idp_sso_url, Unset):
            saml_idp_sso_url = UNSET
        else:
            saml_idp_sso_url = self.saml_idp_sso_url

        saml_idp_slo_url: None | str | Unset
        if isinstance(self.saml_idp_slo_url, Unset):
            saml_idp_slo_url = UNSET
        else:
            saml_idp_slo_url = self.saml_idp_slo_url

        discovery_url: None | str | Unset
        if isinstance(self.discovery_url, Unset):
            discovery_url = UNSET
        else:
            discovery_url = self.discovery_url

        attribute_mapping: dict[str, Any] | Unset = UNSET
        if not isinstance(self.attribute_mapping, Unset):
            attribute_mapping = self.attribute_mapping.to_dict()

        auto_create_users = self.auto_create_users

        allowed_domains: list[str] | Unset = UNSET
        if not isinstance(self.allowed_domains, Unset):
            allowed_domains = self.allowed_domains

        updated_at: None | str | Unset
        if isinstance(self.updated_at, Unset):
            updated_at = UNSET
        elif isinstance(self.updated_at, datetime.datetime):
            updated_at = self.updated_at.isoformat()
        else:
            updated_at = self.updated_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "type": type_,
                "name": name,
                "slug": slug,
                "is_enabled": is_enabled,
                "created_at": created_at,
            }
        )
        if organization_id is not UNSET:
            field_dict["organization_id"] = organization_id
        if client_id is not UNSET:
            field_dict["client_id"] = client_id
        if authorize_url is not UNSET:
            field_dict["authorize_url"] = authorize_url
        if token_url is not UNSET:
            field_dict["token_url"] = token_url
        if userinfo_url is not UNSET:
            field_dict["userinfo_url"] = userinfo_url
        if scopes is not UNSET:
            field_dict["scopes"] = scopes
        if saml_idp_entity_id is not UNSET:
            field_dict["saml_idp_entity_id"] = saml_idp_entity_id
        if saml_idp_sso_url is not UNSET:
            field_dict["saml_idp_sso_url"] = saml_idp_sso_url
        if saml_idp_slo_url is not UNSET:
            field_dict["saml_idp_slo_url"] = saml_idp_slo_url
        if discovery_url is not UNSET:
            field_dict["discovery_url"] = discovery_url
        if attribute_mapping is not UNSET:
            field_dict["attribute_mapping"] = attribute_mapping
        if auto_create_users is not UNSET:
            field_dict["auto_create_users"] = auto_create_users
        if allowed_domains is not UNSET:
            field_dict["allowed_domains"] = allowed_domains
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.sso_provider_admin_response_attribute_mapping import (
            SSOProviderAdminResponseAttributeMapping,
        )

        d = dict(src_dict)
        id = d.pop("id")

        type_ = SSOProviderType(d.pop("type"))

        name = d.pop("name")

        slug = d.pop("slug")

        is_enabled = d.pop("is_enabled")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        def _parse_organization_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        organization_id = _parse_organization_id(d.pop("organization_id", UNSET))

        def _parse_client_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        client_id = _parse_client_id(d.pop("client_id", UNSET))

        def _parse_authorize_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        authorize_url = _parse_authorize_url(d.pop("authorize_url", UNSET))

        def _parse_token_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        token_url = _parse_token_url(d.pop("token_url", UNSET))

        def _parse_userinfo_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        userinfo_url = _parse_userinfo_url(d.pop("userinfo_url", UNSET))

        scopes = d.pop("scopes", UNSET)

        def _parse_saml_idp_entity_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        saml_idp_entity_id = _parse_saml_idp_entity_id(
            d.pop("saml_idp_entity_id", UNSET)
        )

        def _parse_saml_idp_sso_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        saml_idp_sso_url = _parse_saml_idp_sso_url(d.pop("saml_idp_sso_url", UNSET))

        def _parse_saml_idp_slo_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        saml_idp_slo_url = _parse_saml_idp_slo_url(d.pop("saml_idp_slo_url", UNSET))

        def _parse_discovery_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        discovery_url = _parse_discovery_url(d.pop("discovery_url", UNSET))

        _attribute_mapping = d.pop("attribute_mapping", UNSET)
        attribute_mapping: SSOProviderAdminResponseAttributeMapping | Unset
        if isinstance(_attribute_mapping, Unset):
            attribute_mapping = UNSET
        else:
            attribute_mapping = SSOProviderAdminResponseAttributeMapping.from_dict(
                _attribute_mapping
            )

        auto_create_users = d.pop("auto_create_users", UNSET)

        allowed_domains = cast(list[str], d.pop("allowed_domains", UNSET))

        def _parse_updated_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_at_type_0 = datetime.datetime.fromisoformat(data)

                return updated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        updated_at = _parse_updated_at(d.pop("updated_at", UNSET))

        sso_provider_admin_response = cls(
            id=id,
            type_=type_,
            name=name,
            slug=slug,
            is_enabled=is_enabled,
            created_at=created_at,
            organization_id=organization_id,
            client_id=client_id,
            authorize_url=authorize_url,
            token_url=token_url,
            userinfo_url=userinfo_url,
            scopes=scopes,
            saml_idp_entity_id=saml_idp_entity_id,
            saml_idp_sso_url=saml_idp_sso_url,
            saml_idp_slo_url=saml_idp_slo_url,
            discovery_url=discovery_url,
            attribute_mapping=attribute_mapping,
            auto_create_users=auto_create_users,
            allowed_domains=allowed_domains,
            updated_at=updated_at,
        )

        sso_provider_admin_response.additional_properties = d
        return sso_provider_admin_response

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
