from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="OrganizationSettingsLimitsResponse")


@_attrs_define
class OrganizationSettingsLimitsResponse:
    """Response schema showing effective limits for organization settings.

    Attributes:
        allow_2fa (bool):
        allow_custom_branding (bool):
        allow_ip_whitelist (bool):
        allow_quiet_hours (bool):
        allow_sso (bool):
        api_rate_limit (int):
        incident_retention_days (int | None):
        log_retention_days (int):
        max_api_rate_limit (int):
        max_incident_retention_days (int):
        max_log_retention_days (int):
        max_metrics_retention_days (int):
        max_session_timeout_minutes (int):
        metrics_retention_days (int | None):
        session_timeout_minutes (int | None):
        incident_retention_inherited (bool | Unset):  Default: False.
        metrics_retention_inherited (bool | Unset):  Default: False.
    """

    allow_2fa: bool
    allow_custom_branding: bool
    allow_ip_whitelist: bool
    allow_quiet_hours: bool
    allow_sso: bool
    api_rate_limit: int
    incident_retention_days: int | None
    log_retention_days: int
    max_api_rate_limit: int
    max_incident_retention_days: int
    max_log_retention_days: int
    max_metrics_retention_days: int
    max_session_timeout_minutes: int
    metrics_retention_days: int | None
    session_timeout_minutes: int | None
    incident_retention_inherited: bool | Unset = False
    metrics_retention_inherited: bool | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        allow_2fa = self.allow_2fa

        allow_custom_branding = self.allow_custom_branding

        allow_ip_whitelist = self.allow_ip_whitelist

        allow_quiet_hours = self.allow_quiet_hours

        allow_sso = self.allow_sso

        api_rate_limit = self.api_rate_limit

        incident_retention_days: int | None
        incident_retention_days = self.incident_retention_days

        log_retention_days = self.log_retention_days

        max_api_rate_limit = self.max_api_rate_limit

        max_incident_retention_days = self.max_incident_retention_days

        max_log_retention_days = self.max_log_retention_days

        max_metrics_retention_days = self.max_metrics_retention_days

        max_session_timeout_minutes = self.max_session_timeout_minutes

        metrics_retention_days: int | None
        metrics_retention_days = self.metrics_retention_days

        session_timeout_minutes: int | None
        session_timeout_minutes = self.session_timeout_minutes

        incident_retention_inherited = self.incident_retention_inherited

        metrics_retention_inherited = self.metrics_retention_inherited

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "allow_2fa": allow_2fa,
                "allow_custom_branding": allow_custom_branding,
                "allow_ip_whitelist": allow_ip_whitelist,
                "allow_quiet_hours": allow_quiet_hours,
                "allow_sso": allow_sso,
                "api_rate_limit": api_rate_limit,
                "incident_retention_days": incident_retention_days,
                "log_retention_days": log_retention_days,
                "max_api_rate_limit": max_api_rate_limit,
                "max_incident_retention_days": max_incident_retention_days,
                "max_log_retention_days": max_log_retention_days,
                "max_metrics_retention_days": max_metrics_retention_days,
                "max_session_timeout_minutes": max_session_timeout_minutes,
                "metrics_retention_days": metrics_retention_days,
                "session_timeout_minutes": session_timeout_minutes,
            }
        )
        if incident_retention_inherited is not UNSET:
            field_dict["incident_retention_inherited"] = incident_retention_inherited
        if metrics_retention_inherited is not UNSET:
            field_dict["metrics_retention_inherited"] = metrics_retention_inherited

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        allow_2fa = d.pop("allow_2fa")

        allow_custom_branding = d.pop("allow_custom_branding")

        allow_ip_whitelist = d.pop("allow_ip_whitelist")

        allow_quiet_hours = d.pop("allow_quiet_hours")

        allow_sso = d.pop("allow_sso")

        api_rate_limit = d.pop("api_rate_limit")

        def _parse_incident_retention_days(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        incident_retention_days = _parse_incident_retention_days(
            d.pop("incident_retention_days")
        )

        log_retention_days = d.pop("log_retention_days")

        max_api_rate_limit = d.pop("max_api_rate_limit")

        max_incident_retention_days = d.pop("max_incident_retention_days")

        max_log_retention_days = d.pop("max_log_retention_days")

        max_metrics_retention_days = d.pop("max_metrics_retention_days")

        max_session_timeout_minutes = d.pop("max_session_timeout_minutes")

        def _parse_metrics_retention_days(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        metrics_retention_days = _parse_metrics_retention_days(
            d.pop("metrics_retention_days")
        )

        def _parse_session_timeout_minutes(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        session_timeout_minutes = _parse_session_timeout_minutes(
            d.pop("session_timeout_minutes")
        )

        incident_retention_inherited = d.pop("incident_retention_inherited", UNSET)

        metrics_retention_inherited = d.pop("metrics_retention_inherited", UNSET)

        organization_settings_limits_response = cls(
            allow_2fa=allow_2fa,
            allow_custom_branding=allow_custom_branding,
            allow_ip_whitelist=allow_ip_whitelist,
            allow_quiet_hours=allow_quiet_hours,
            allow_sso=allow_sso,
            api_rate_limit=api_rate_limit,
            incident_retention_days=incident_retention_days,
            log_retention_days=log_retention_days,
            max_api_rate_limit=max_api_rate_limit,
            max_incident_retention_days=max_incident_retention_days,
            max_log_retention_days=max_log_retention_days,
            max_metrics_retention_days=max_metrics_retention_days,
            max_session_timeout_minutes=max_session_timeout_minutes,
            metrics_retention_days=metrics_retention_days,
            session_timeout_minutes=session_timeout_minutes,
            incident_retention_inherited=incident_retention_inherited,
            metrics_retention_inherited=metrics_retention_inherited,
        )

        organization_settings_limits_response.additional_properties = d
        return organization_settings_limits_response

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
