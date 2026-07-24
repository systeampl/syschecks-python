from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

T = TypeVar("T", bound="OrganizationSettingsLimitsResponse")


@_attrs_define
class OrganizationSettingsLimitsResponse:
    """Response schema showing effective limits for organization settings.

    Attributes:
        log_retention_days (int):
        incident_retention_days (int):
        metrics_retention_days (int):
        session_timeout_minutes (int):
        api_rate_limit (int):
        max_log_retention_days (int):
        max_incident_retention_days (int):
        max_metrics_retention_days (int):
        max_session_timeout_minutes (int):
        max_api_rate_limit (int):
        allow_2fa (bool):
        allow_ip_whitelist (bool):
        allow_custom_branding (bool):
        allow_quiet_hours (bool):
        allow_sso (bool):
    """

    log_retention_days: int
    incident_retention_days: int
    metrics_retention_days: int
    session_timeout_minutes: int
    api_rate_limit: int
    max_log_retention_days: int
    max_incident_retention_days: int
    max_metrics_retention_days: int
    max_session_timeout_minutes: int
    max_api_rate_limit: int
    allow_2fa: bool
    allow_ip_whitelist: bool
    allow_custom_branding: bool
    allow_quiet_hours: bool
    allow_sso: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        log_retention_days = self.log_retention_days

        incident_retention_days = self.incident_retention_days

        metrics_retention_days = self.metrics_retention_days

        session_timeout_minutes = self.session_timeout_minutes

        api_rate_limit = self.api_rate_limit

        max_log_retention_days = self.max_log_retention_days

        max_incident_retention_days = self.max_incident_retention_days

        max_metrics_retention_days = self.max_metrics_retention_days

        max_session_timeout_minutes = self.max_session_timeout_minutes

        max_api_rate_limit = self.max_api_rate_limit

        allow_2fa = self.allow_2fa

        allow_ip_whitelist = self.allow_ip_whitelist

        allow_custom_branding = self.allow_custom_branding

        allow_quiet_hours = self.allow_quiet_hours

        allow_sso = self.allow_sso

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "log_retention_days": log_retention_days,
                "incident_retention_days": incident_retention_days,
                "metrics_retention_days": metrics_retention_days,
                "session_timeout_minutes": session_timeout_minutes,
                "api_rate_limit": api_rate_limit,
                "max_log_retention_days": max_log_retention_days,
                "max_incident_retention_days": max_incident_retention_days,
                "max_metrics_retention_days": max_metrics_retention_days,
                "max_session_timeout_minutes": max_session_timeout_minutes,
                "max_api_rate_limit": max_api_rate_limit,
                "allow_2fa": allow_2fa,
                "allow_ip_whitelist": allow_ip_whitelist,
                "allow_custom_branding": allow_custom_branding,
                "allow_quiet_hours": allow_quiet_hours,
                "allow_sso": allow_sso,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        log_retention_days = d.pop("log_retention_days")

        incident_retention_days = d.pop("incident_retention_days")

        metrics_retention_days = d.pop("metrics_retention_days")

        session_timeout_minutes = d.pop("session_timeout_minutes")

        api_rate_limit = d.pop("api_rate_limit")

        max_log_retention_days = d.pop("max_log_retention_days")

        max_incident_retention_days = d.pop("max_incident_retention_days")

        max_metrics_retention_days = d.pop("max_metrics_retention_days")

        max_session_timeout_minutes = d.pop("max_session_timeout_minutes")

        max_api_rate_limit = d.pop("max_api_rate_limit")

        allow_2fa = d.pop("allow_2fa")

        allow_ip_whitelist = d.pop("allow_ip_whitelist")

        allow_custom_branding = d.pop("allow_custom_branding")

        allow_quiet_hours = d.pop("allow_quiet_hours")

        allow_sso = d.pop("allow_sso")

        organization_settings_limits_response = cls(
            log_retention_days=log_retention_days,
            incident_retention_days=incident_retention_days,
            metrics_retention_days=metrics_retention_days,
            session_timeout_minutes=session_timeout_minutes,
            api_rate_limit=api_rate_limit,
            max_log_retention_days=max_log_retention_days,
            max_incident_retention_days=max_incident_retention_days,
            max_metrics_retention_days=max_metrics_retention_days,
            max_session_timeout_minutes=max_session_timeout_minutes,
            max_api_rate_limit=max_api_rate_limit,
            allow_2fa=allow_2fa,
            allow_ip_whitelist=allow_ip_whitelist,
            allow_custom_branding=allow_custom_branding,
            allow_quiet_hours=allow_quiet_hours,
            allow_sso=allow_sso,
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
