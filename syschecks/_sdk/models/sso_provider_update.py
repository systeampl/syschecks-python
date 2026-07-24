from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.sso_provider_update_attribute_mapping_type_0 import (
        SSOProviderUpdateAttributeMappingType0,
    )


T = TypeVar("T", bound="SSOProviderUpdate")


@_attrs_define
class SSOProviderUpdate:
    """Update an SSO provider (admin). All optional.

    Attributes:
        name (None | str | Unset):
        is_enabled (bool | None | Unset):
        client_id (None | str | Unset):
        client_secret (None | str | Unset):
        authorize_url (None | str | Unset):
        token_url (None | str | Unset):
        userinfo_url (None | str | Unset):
        scopes (None | str | Unset):
        saml_idp_entity_id (None | str | Unset):
        saml_idp_sso_url (None | str | Unset):
        saml_idp_slo_url (None | str | Unset):
        saml_idp_x509_cert (None | str | Unset):
        discovery_url (None | str | Unset):
        attribute_mapping (None | SSOProviderUpdateAttributeMappingType0 | Unset):
        auto_create_users (bool | None | Unset):
        allowed_domains (list[str] | None | Unset):
    """

    name: None | str | Unset = UNSET
    is_enabled: bool | None | Unset = UNSET
    client_id: None | str | Unset = UNSET
    client_secret: None | str | Unset = UNSET
    authorize_url: None | str | Unset = UNSET
    token_url: None | str | Unset = UNSET
    userinfo_url: None | str | Unset = UNSET
    scopes: None | str | Unset = UNSET
    saml_idp_entity_id: None | str | Unset = UNSET
    saml_idp_sso_url: None | str | Unset = UNSET
    saml_idp_slo_url: None | str | Unset = UNSET
    saml_idp_x509_cert: None | str | Unset = UNSET
    discovery_url: None | str | Unset = UNSET
    attribute_mapping: None | SSOProviderUpdateAttributeMappingType0 | Unset = UNSET
    auto_create_users: bool | None | Unset = UNSET
    allowed_domains: list[str] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.sso_provider_update_attribute_mapping_type_0 import (
            SSOProviderUpdateAttributeMappingType0,
        )

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        is_enabled: bool | None | Unset
        if isinstance(self.is_enabled, Unset):
            is_enabled = UNSET
        else:
            is_enabled = self.is_enabled

        client_id: None | str | Unset
        if isinstance(self.client_id, Unset):
            client_id = UNSET
        else:
            client_id = self.client_id

        client_secret: None | str | Unset
        if isinstance(self.client_secret, Unset):
            client_secret = UNSET
        else:
            client_secret = self.client_secret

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

        scopes: None | str | Unset
        if isinstance(self.scopes, Unset):
            scopes = UNSET
        else:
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

        saml_idp_x509_cert: None | str | Unset
        if isinstance(self.saml_idp_x509_cert, Unset):
            saml_idp_x509_cert = UNSET
        else:
            saml_idp_x509_cert = self.saml_idp_x509_cert

        discovery_url: None | str | Unset
        if isinstance(self.discovery_url, Unset):
            discovery_url = UNSET
        else:
            discovery_url = self.discovery_url

        attribute_mapping: dict[str, Any] | None | Unset
        if isinstance(self.attribute_mapping, Unset):
            attribute_mapping = UNSET
        elif isinstance(self.attribute_mapping, SSOProviderUpdateAttributeMappingType0):
            attribute_mapping = self.attribute_mapping.to_dict()
        else:
            attribute_mapping = self.attribute_mapping

        auto_create_users: bool | None | Unset
        if isinstance(self.auto_create_users, Unset):
            auto_create_users = UNSET
        else:
            auto_create_users = self.auto_create_users

        allowed_domains: list[str] | None | Unset
        if isinstance(self.allowed_domains, Unset):
            allowed_domains = UNSET
        elif isinstance(self.allowed_domains, list):
            allowed_domains = self.allowed_domains

        else:
            allowed_domains = self.allowed_domains

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if is_enabled is not UNSET:
            field_dict["is_enabled"] = is_enabled
        if client_id is not UNSET:
            field_dict["client_id"] = client_id
        if client_secret is not UNSET:
            field_dict["client_secret"] = client_secret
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
        if saml_idp_x509_cert is not UNSET:
            field_dict["saml_idp_x509_cert"] = saml_idp_x509_cert
        if discovery_url is not UNSET:
            field_dict["discovery_url"] = discovery_url
        if attribute_mapping is not UNSET:
            field_dict["attribute_mapping"] = attribute_mapping
        if auto_create_users is not UNSET:
            field_dict["auto_create_users"] = auto_create_users
        if allowed_domains is not UNSET:
            field_dict["allowed_domains"] = allowed_domains

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.sso_provider_update_attribute_mapping_type_0 import (
            SSOProviderUpdateAttributeMappingType0,
        )

        d = dict(src_dict)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_is_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_enabled = _parse_is_enabled(d.pop("is_enabled", UNSET))

        def _parse_client_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        client_id = _parse_client_id(d.pop("client_id", UNSET))

        def _parse_client_secret(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        client_secret = _parse_client_secret(d.pop("client_secret", UNSET))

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

        def _parse_scopes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        scopes = _parse_scopes(d.pop("scopes", UNSET))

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

        def _parse_saml_idp_x509_cert(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        saml_idp_x509_cert = _parse_saml_idp_x509_cert(
            d.pop("saml_idp_x509_cert", UNSET)
        )

        def _parse_discovery_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        discovery_url = _parse_discovery_url(d.pop("discovery_url", UNSET))

        def _parse_attribute_mapping(
            data: object,
        ) -> None | SSOProviderUpdateAttributeMappingType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                attribute_mapping_type_0 = (
                    SSOProviderUpdateAttributeMappingType0.from_dict(data)
                )

                return attribute_mapping_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SSOProviderUpdateAttributeMappingType0 | Unset, data)

        attribute_mapping = _parse_attribute_mapping(d.pop("attribute_mapping", UNSET))

        def _parse_auto_create_users(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        auto_create_users = _parse_auto_create_users(d.pop("auto_create_users", UNSET))

        def _parse_allowed_domains(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                allowed_domains_type_0 = cast(list[str], data)

                return allowed_domains_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        allowed_domains = _parse_allowed_domains(d.pop("allowed_domains", UNSET))

        sso_provider_update = cls(
            name=name,
            is_enabled=is_enabled,
            client_id=client_id,
            client_secret=client_secret,
            authorize_url=authorize_url,
            token_url=token_url,
            userinfo_url=userinfo_url,
            scopes=scopes,
            saml_idp_entity_id=saml_idp_entity_id,
            saml_idp_sso_url=saml_idp_sso_url,
            saml_idp_slo_url=saml_idp_slo_url,
            saml_idp_x509_cert=saml_idp_x509_cert,
            discovery_url=discovery_url,
            attribute_mapping=attribute_mapping,
            auto_create_users=auto_create_users,
            allowed_domains=allowed_domains,
        )

        sso_provider_update.additional_properties = d
        return sso_provider_update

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
