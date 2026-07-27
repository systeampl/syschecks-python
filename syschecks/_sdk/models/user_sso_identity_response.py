from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.sso_provider_type import SSOProviderType
from ..types import UNSET, Unset

T = TypeVar("T", bound="UserSSOIdentityResponse")


@_attrs_define
class UserSSOIdentityResponse:
    """User's linked SSO identity.

    Attributes:
        id (int):
        provider_id (int):
        provider_name (str):
        provider_type (SSOProviderType):
        provider_slug (str):
        created_at (datetime.datetime):
        provider_email (None | str | Unset):
        last_login_at (datetime.datetime | None | Unset):
        login_count (int | Unset):  Default: 0.
    """

    id: int
    provider_id: int
    provider_name: str
    provider_type: SSOProviderType
    provider_slug: str
    created_at: datetime.datetime
    provider_email: None | str | Unset = UNSET
    last_login_at: datetime.datetime | None | Unset = UNSET
    login_count: int | Unset = 0
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        provider_id = self.provider_id

        provider_name = self.provider_name

        provider_type = self.provider_type.value

        provider_slug = self.provider_slug

        created_at = self.created_at.isoformat()

        provider_email: None | str | Unset
        if isinstance(self.provider_email, Unset):
            provider_email = UNSET
        else:
            provider_email = self.provider_email

        last_login_at: None | str | Unset
        if isinstance(self.last_login_at, Unset):
            last_login_at = UNSET
        elif isinstance(self.last_login_at, datetime.datetime):
            last_login_at = self.last_login_at.isoformat()
        else:
            last_login_at = self.last_login_at

        login_count = self.login_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "provider_id": provider_id,
                "provider_name": provider_name,
                "provider_type": provider_type,
                "provider_slug": provider_slug,
                "created_at": created_at,
            }
        )
        if provider_email is not UNSET:
            field_dict["provider_email"] = provider_email
        if last_login_at is not UNSET:
            field_dict["last_login_at"] = last_login_at
        if login_count is not UNSET:
            field_dict["login_count"] = login_count

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        provider_id = d.pop("provider_id")

        provider_name = d.pop("provider_name")

        provider_type = SSOProviderType(d.pop("provider_type"))

        provider_slug = d.pop("provider_slug")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        def _parse_provider_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        provider_email = _parse_provider_email(d.pop("provider_email", UNSET))

        def _parse_last_login_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_login_at_type_0 = datetime.datetime.fromisoformat(data)

                return last_login_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_login_at = _parse_last_login_at(d.pop("last_login_at", UNSET))

        login_count = d.pop("login_count", UNSET)

        user_sso_identity_response = cls(
            id=id,
            provider_id=provider_id,
            provider_name=provider_name,
            provider_type=provider_type,
            provider_slug=provider_slug,
            created_at=created_at,
            provider_email=provider_email,
            last_login_at=last_login_at,
            login_count=login_count,
        )

        user_sso_identity_response.additional_properties = d
        return user_sso_identity_response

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
