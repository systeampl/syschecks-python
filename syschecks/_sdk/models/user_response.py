from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.user_role import UserRole
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.user_response_notification_preferences import (
        UserResponseNotificationPreferences,
    )


T = TypeVar("T", bound="UserResponse")


@_attrs_define
class UserResponse:
    """
    Attributes:
        created_at (str):
        email (str):
        id (int):
        is_active (bool):
        updated_at (str):
        avatar_url (None | str | Unset):
        bio (None | str | Unset):
        company (None | str | Unset):
        country (None | str | Unset):
        full_name (None | str | Unset):
        has_completed_onboarding (bool | Unset):  Default: False.
        has_password_login (bool | Unset):  Default: True.
        is_mfa_enabled (bool | Unset):  Default: False.
        is_suspended (bool | Unset):  Default: False.
        is_verified (bool | Unset):  Default: False.
        job_title (None | str | Unset):
        language (str | Unset):  Default: 'en'.
        last_login_at (None | str | Unset):
        login_count (int | Unset):  Default: 0.
        mfa_enabled_at (None | str | Unset):
        notification_preferences (UserResponseNotificationPreferences | Unset):
        phone (None | str | Unset):
        role (None | Unset | UserRole):  Default: UserRole.USER.
        suspended_at (None | str | Unset):
        suspended_reason (None | str | Unset):
        timezone (str | Unset):  Default: 'UTC'.
    """

    created_at: str
    email: str
    id: int
    is_active: bool
    updated_at: str
    avatar_url: None | str | Unset = UNSET
    bio: None | str | Unset = UNSET
    company: None | str | Unset = UNSET
    country: None | str | Unset = UNSET
    full_name: None | str | Unset = UNSET
    has_completed_onboarding: bool | Unset = False
    has_password_login: bool | Unset = True
    is_mfa_enabled: bool | Unset = False
    is_suspended: bool | Unset = False
    is_verified: bool | Unset = False
    job_title: None | str | Unset = UNSET
    language: str | Unset = "en"
    last_login_at: None | str | Unset = UNSET
    login_count: int | Unset = 0
    mfa_enabled_at: None | str | Unset = UNSET
    notification_preferences: UserResponseNotificationPreferences | Unset = UNSET
    phone: None | str | Unset = UNSET
    role: None | Unset | UserRole = UserRole.USER
    suspended_at: None | str | Unset = UNSET
    suspended_reason: None | str | Unset = UNSET
    timezone: str | Unset = "UTC"
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        created_at = self.created_at

        email = self.email

        id = self.id

        is_active = self.is_active

        updated_at = self.updated_at

        avatar_url: None | str | Unset
        if isinstance(self.avatar_url, Unset):
            avatar_url = UNSET
        else:
            avatar_url = self.avatar_url

        bio: None | str | Unset
        if isinstance(self.bio, Unset):
            bio = UNSET
        else:
            bio = self.bio

        company: None | str | Unset
        if isinstance(self.company, Unset):
            company = UNSET
        else:
            company = self.company

        country: None | str | Unset
        if isinstance(self.country, Unset):
            country = UNSET
        else:
            country = self.country

        full_name: None | str | Unset
        if isinstance(self.full_name, Unset):
            full_name = UNSET
        else:
            full_name = self.full_name

        has_completed_onboarding = self.has_completed_onboarding

        has_password_login = self.has_password_login

        is_mfa_enabled = self.is_mfa_enabled

        is_suspended = self.is_suspended

        is_verified = self.is_verified

        job_title: None | str | Unset
        if isinstance(self.job_title, Unset):
            job_title = UNSET
        else:
            job_title = self.job_title

        language = self.language

        last_login_at: None | str | Unset
        if isinstance(self.last_login_at, Unset):
            last_login_at = UNSET
        else:
            last_login_at = self.last_login_at

        login_count = self.login_count

        mfa_enabled_at: None | str | Unset
        if isinstance(self.mfa_enabled_at, Unset):
            mfa_enabled_at = UNSET
        else:
            mfa_enabled_at = self.mfa_enabled_at

        notification_preferences: dict[str, Any] | Unset = UNSET
        if not isinstance(self.notification_preferences, Unset):
            notification_preferences = self.notification_preferences.to_dict()

        phone: None | str | Unset
        if isinstance(self.phone, Unset):
            phone = UNSET
        else:
            phone = self.phone

        role: None | str | Unset
        if isinstance(self.role, Unset):
            role = UNSET
        elif isinstance(self.role, UserRole):
            role = self.role.value
        else:
            role = self.role

        suspended_at: None | str | Unset
        if isinstance(self.suspended_at, Unset):
            suspended_at = UNSET
        else:
            suspended_at = self.suspended_at

        suspended_reason: None | str | Unset
        if isinstance(self.suspended_reason, Unset):
            suspended_reason = UNSET
        else:
            suspended_reason = self.suspended_reason

        timezone = self.timezone

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "created_at": created_at,
                "email": email,
                "id": id,
                "is_active": is_active,
                "updated_at": updated_at,
            }
        )
        if avatar_url is not UNSET:
            field_dict["avatar_url"] = avatar_url
        if bio is not UNSET:
            field_dict["bio"] = bio
        if company is not UNSET:
            field_dict["company"] = company
        if country is not UNSET:
            field_dict["country"] = country
        if full_name is not UNSET:
            field_dict["full_name"] = full_name
        if has_completed_onboarding is not UNSET:
            field_dict["has_completed_onboarding"] = has_completed_onboarding
        if has_password_login is not UNSET:
            field_dict["has_password_login"] = has_password_login
        if is_mfa_enabled is not UNSET:
            field_dict["is_mfa_enabled"] = is_mfa_enabled
        if is_suspended is not UNSET:
            field_dict["is_suspended"] = is_suspended
        if is_verified is not UNSET:
            field_dict["is_verified"] = is_verified
        if job_title is not UNSET:
            field_dict["job_title"] = job_title
        if language is not UNSET:
            field_dict["language"] = language
        if last_login_at is not UNSET:
            field_dict["last_login_at"] = last_login_at
        if login_count is not UNSET:
            field_dict["login_count"] = login_count
        if mfa_enabled_at is not UNSET:
            field_dict["mfa_enabled_at"] = mfa_enabled_at
        if notification_preferences is not UNSET:
            field_dict["notification_preferences"] = notification_preferences
        if phone is not UNSET:
            field_dict["phone"] = phone
        if role is not UNSET:
            field_dict["role"] = role
        if suspended_at is not UNSET:
            field_dict["suspended_at"] = suspended_at
        if suspended_reason is not UNSET:
            field_dict["suspended_reason"] = suspended_reason
        if timezone is not UNSET:
            field_dict["timezone"] = timezone

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.user_response_notification_preferences import (
            UserResponseNotificationPreferences,
        )

        d = dict(src_dict)
        created_at = d.pop("created_at")

        email = d.pop("email")

        id = d.pop("id")

        is_active = d.pop("is_active")

        updated_at = d.pop("updated_at")

        def _parse_avatar_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        avatar_url = _parse_avatar_url(d.pop("avatar_url", UNSET))

        def _parse_bio(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bio = _parse_bio(d.pop("bio", UNSET))

        def _parse_company(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        company = _parse_company(d.pop("company", UNSET))

        def _parse_country(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        country = _parse_country(d.pop("country", UNSET))

        def _parse_full_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        full_name = _parse_full_name(d.pop("full_name", UNSET))

        has_completed_onboarding = d.pop("has_completed_onboarding", UNSET)

        has_password_login = d.pop("has_password_login", UNSET)

        is_mfa_enabled = d.pop("is_mfa_enabled", UNSET)

        is_suspended = d.pop("is_suspended", UNSET)

        is_verified = d.pop("is_verified", UNSET)

        def _parse_job_title(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        job_title = _parse_job_title(d.pop("job_title", UNSET))

        language = d.pop("language", UNSET)

        def _parse_last_login_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        last_login_at = _parse_last_login_at(d.pop("last_login_at", UNSET))

        login_count = d.pop("login_count", UNSET)

        def _parse_mfa_enabled_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mfa_enabled_at = _parse_mfa_enabled_at(d.pop("mfa_enabled_at", UNSET))

        _notification_preferences = d.pop("notification_preferences", UNSET)
        notification_preferences: UserResponseNotificationPreferences | Unset
        if isinstance(_notification_preferences, Unset):
            notification_preferences = UNSET
        else:
            notification_preferences = UserResponseNotificationPreferences.from_dict(
                _notification_preferences
            )

        def _parse_phone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        phone = _parse_phone(d.pop("phone", UNSET))

        def _parse_role(data: object) -> None | Unset | UserRole:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                role_type_0 = UserRole(data)

                return role_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UserRole, data)

        role = _parse_role(d.pop("role", UNSET))

        def _parse_suspended_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        suspended_at = _parse_suspended_at(d.pop("suspended_at", UNSET))

        def _parse_suspended_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        suspended_reason = _parse_suspended_reason(d.pop("suspended_reason", UNSET))

        timezone = d.pop("timezone", UNSET)

        user_response = cls(
            created_at=created_at,
            email=email,
            id=id,
            is_active=is_active,
            updated_at=updated_at,
            avatar_url=avatar_url,
            bio=bio,
            company=company,
            country=country,
            full_name=full_name,
            has_completed_onboarding=has_completed_onboarding,
            has_password_login=has_password_login,
            is_mfa_enabled=is_mfa_enabled,
            is_suspended=is_suspended,
            is_verified=is_verified,
            job_title=job_title,
            language=language,
            last_login_at=last_login_at,
            login_count=login_count,
            mfa_enabled_at=mfa_enabled_at,
            notification_preferences=notification_preferences,
            phone=phone,
            role=role,
            suspended_at=suspended_at,
            suspended_reason=suspended_reason,
            timezone=timezone,
        )

        user_response.additional_properties = d
        return user_response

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
