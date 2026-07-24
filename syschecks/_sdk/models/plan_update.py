from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.plan_type import PlanType
from ..types import UNSET, Unset

T = TypeVar("T", bound="PlanUpdate")


@_attrs_define
class PlanUpdate:
    """
    Attributes:
        pagespeed_max_locations (int | None | Unset):
        pagespeed_min_interval (int | None | Unset):
        name (None | str | Unset):
        type_ (None | PlanType | Unset):
        max_checks (int | None | Unset):
        max_team_members (int | None | Unset):
        max_projects (int | None | Unset):
        max_notification_channels (int | None | Unset):
        min_check_interval (int | None | Unset):
        sms_credits (int | None | Unset):
        email_credits (int | None | Unset):
        log_retention_days (int | None | Unset):
        max_log_retention_days (int | None | Unset):
        max_incident_retention_days (int | None | Unset):
        max_metrics_retention_days (int | None | Unset):
        max_session_timeout_minutes (int | None | Unset):
        api_rate_limit (int | None | Unset):
        max_user_tokens (int | None | Unset):
        max_org_tokens (int | None | Unset):
        api_access (bool | None | Unset):
        custom_dns_servers (bool | None | Unset):
        multi_record_dns (bool | None | Unset):
        whois_monitoring (bool | None | Unset):
        ssl_monitoring (bool | None | Unset):
        allow_2fa (bool | None | Unset):
        allow_ip_whitelist (bool | None | Unset):
        allow_custom_branding (bool | None | Unset):
        allow_quiet_hours (bool | None | Unset):
        allow_sso (bool | None | Unset):
        price_monthly (float | None | Unset):
        price_yearly (float | None | Unset):
        is_active (bool | None | Unset):
        is_public (bool | None | Unset):
        stripe_price_id (None | str | Unset):
    """

    pagespeed_max_locations: int | None | Unset = UNSET
    pagespeed_min_interval: int | None | Unset = UNSET
    name: None | str | Unset = UNSET
    type_: None | PlanType | Unset = UNSET
    max_checks: int | None | Unset = UNSET
    max_team_members: int | None | Unset = UNSET
    max_projects: int | None | Unset = UNSET
    max_notification_channels: int | None | Unset = UNSET
    min_check_interval: int | None | Unset = UNSET
    sms_credits: int | None | Unset = UNSET
    email_credits: int | None | Unset = UNSET
    log_retention_days: int | None | Unset = UNSET
    max_log_retention_days: int | None | Unset = UNSET
    max_incident_retention_days: int | None | Unset = UNSET
    max_metrics_retention_days: int | None | Unset = UNSET
    max_session_timeout_minutes: int | None | Unset = UNSET
    api_rate_limit: int | None | Unset = UNSET
    max_user_tokens: int | None | Unset = UNSET
    max_org_tokens: int | None | Unset = UNSET
    api_access: bool | None | Unset = UNSET
    custom_dns_servers: bool | None | Unset = UNSET
    multi_record_dns: bool | None | Unset = UNSET
    whois_monitoring: bool | None | Unset = UNSET
    ssl_monitoring: bool | None | Unset = UNSET
    allow_2fa: bool | None | Unset = UNSET
    allow_ip_whitelist: bool | None | Unset = UNSET
    allow_custom_branding: bool | None | Unset = UNSET
    allow_quiet_hours: bool | None | Unset = UNSET
    allow_sso: bool | None | Unset = UNSET
    price_monthly: float | None | Unset = UNSET
    price_yearly: float | None | Unset = UNSET
    is_active: bool | None | Unset = UNSET
    is_public: bool | None | Unset = UNSET
    stripe_price_id: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        pagespeed_max_locations: int | None | Unset
        if isinstance(self.pagespeed_max_locations, Unset):
            pagespeed_max_locations = UNSET
        else:
            pagespeed_max_locations = self.pagespeed_max_locations

        pagespeed_min_interval: int | None | Unset
        if isinstance(self.pagespeed_min_interval, Unset):
            pagespeed_min_interval = UNSET
        else:
            pagespeed_min_interval = self.pagespeed_min_interval

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        type_: None | str | Unset
        if isinstance(self.type_, Unset):
            type_ = UNSET
        elif isinstance(self.type_, PlanType):
            type_ = self.type_.value
        else:
            type_ = self.type_

        max_checks: int | None | Unset
        if isinstance(self.max_checks, Unset):
            max_checks = UNSET
        else:
            max_checks = self.max_checks

        max_team_members: int | None | Unset
        if isinstance(self.max_team_members, Unset):
            max_team_members = UNSET
        else:
            max_team_members = self.max_team_members

        max_projects: int | None | Unset
        if isinstance(self.max_projects, Unset):
            max_projects = UNSET
        else:
            max_projects = self.max_projects

        max_notification_channels: int | None | Unset
        if isinstance(self.max_notification_channels, Unset):
            max_notification_channels = UNSET
        else:
            max_notification_channels = self.max_notification_channels

        min_check_interval: int | None | Unset
        if isinstance(self.min_check_interval, Unset):
            min_check_interval = UNSET
        else:
            min_check_interval = self.min_check_interval

        sms_credits: int | None | Unset
        if isinstance(self.sms_credits, Unset):
            sms_credits = UNSET
        else:
            sms_credits = self.sms_credits

        email_credits: int | None | Unset
        if isinstance(self.email_credits, Unset):
            email_credits = UNSET
        else:
            email_credits = self.email_credits

        log_retention_days: int | None | Unset
        if isinstance(self.log_retention_days, Unset):
            log_retention_days = UNSET
        else:
            log_retention_days = self.log_retention_days

        max_log_retention_days: int | None | Unset
        if isinstance(self.max_log_retention_days, Unset):
            max_log_retention_days = UNSET
        else:
            max_log_retention_days = self.max_log_retention_days

        max_incident_retention_days: int | None | Unset
        if isinstance(self.max_incident_retention_days, Unset):
            max_incident_retention_days = UNSET
        else:
            max_incident_retention_days = self.max_incident_retention_days

        max_metrics_retention_days: int | None | Unset
        if isinstance(self.max_metrics_retention_days, Unset):
            max_metrics_retention_days = UNSET
        else:
            max_metrics_retention_days = self.max_metrics_retention_days

        max_session_timeout_minutes: int | None | Unset
        if isinstance(self.max_session_timeout_minutes, Unset):
            max_session_timeout_minutes = UNSET
        else:
            max_session_timeout_minutes = self.max_session_timeout_minutes

        api_rate_limit: int | None | Unset
        if isinstance(self.api_rate_limit, Unset):
            api_rate_limit = UNSET
        else:
            api_rate_limit = self.api_rate_limit

        max_user_tokens: int | None | Unset
        if isinstance(self.max_user_tokens, Unset):
            max_user_tokens = UNSET
        else:
            max_user_tokens = self.max_user_tokens

        max_org_tokens: int | None | Unset
        if isinstance(self.max_org_tokens, Unset):
            max_org_tokens = UNSET
        else:
            max_org_tokens = self.max_org_tokens

        api_access: bool | None | Unset
        if isinstance(self.api_access, Unset):
            api_access = UNSET
        else:
            api_access = self.api_access

        custom_dns_servers: bool | None | Unset
        if isinstance(self.custom_dns_servers, Unset):
            custom_dns_servers = UNSET
        else:
            custom_dns_servers = self.custom_dns_servers

        multi_record_dns: bool | None | Unset
        if isinstance(self.multi_record_dns, Unset):
            multi_record_dns = UNSET
        else:
            multi_record_dns = self.multi_record_dns

        whois_monitoring: bool | None | Unset
        if isinstance(self.whois_monitoring, Unset):
            whois_monitoring = UNSET
        else:
            whois_monitoring = self.whois_monitoring

        ssl_monitoring: bool | None | Unset
        if isinstance(self.ssl_monitoring, Unset):
            ssl_monitoring = UNSET
        else:
            ssl_monitoring = self.ssl_monitoring

        allow_2fa: bool | None | Unset
        if isinstance(self.allow_2fa, Unset):
            allow_2fa = UNSET
        else:
            allow_2fa = self.allow_2fa

        allow_ip_whitelist: bool | None | Unset
        if isinstance(self.allow_ip_whitelist, Unset):
            allow_ip_whitelist = UNSET
        else:
            allow_ip_whitelist = self.allow_ip_whitelist

        allow_custom_branding: bool | None | Unset
        if isinstance(self.allow_custom_branding, Unset):
            allow_custom_branding = UNSET
        else:
            allow_custom_branding = self.allow_custom_branding

        allow_quiet_hours: bool | None | Unset
        if isinstance(self.allow_quiet_hours, Unset):
            allow_quiet_hours = UNSET
        else:
            allow_quiet_hours = self.allow_quiet_hours

        allow_sso: bool | None | Unset
        if isinstance(self.allow_sso, Unset):
            allow_sso = UNSET
        else:
            allow_sso = self.allow_sso

        price_monthly: float | None | Unset
        if isinstance(self.price_monthly, Unset):
            price_monthly = UNSET
        else:
            price_monthly = self.price_monthly

        price_yearly: float | None | Unset
        if isinstance(self.price_yearly, Unset):
            price_yearly = UNSET
        else:
            price_yearly = self.price_yearly

        is_active: bool | None | Unset
        if isinstance(self.is_active, Unset):
            is_active = UNSET
        else:
            is_active = self.is_active

        is_public: bool | None | Unset
        if isinstance(self.is_public, Unset):
            is_public = UNSET
        else:
            is_public = self.is_public

        stripe_price_id: None | str | Unset
        if isinstance(self.stripe_price_id, Unset):
            stripe_price_id = UNSET
        else:
            stripe_price_id = self.stripe_price_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if pagespeed_max_locations is not UNSET:
            field_dict["pagespeed_max_locations"] = pagespeed_max_locations
        if pagespeed_min_interval is not UNSET:
            field_dict["pagespeed_min_interval"] = pagespeed_min_interval
        if name is not UNSET:
            field_dict["name"] = name
        if type_ is not UNSET:
            field_dict["type"] = type_
        if max_checks is not UNSET:
            field_dict["max_checks"] = max_checks
        if max_team_members is not UNSET:
            field_dict["max_team_members"] = max_team_members
        if max_projects is not UNSET:
            field_dict["max_projects"] = max_projects
        if max_notification_channels is not UNSET:
            field_dict["max_notification_channels"] = max_notification_channels
        if min_check_interval is not UNSET:
            field_dict["min_check_interval"] = min_check_interval
        if sms_credits is not UNSET:
            field_dict["sms_credits"] = sms_credits
        if email_credits is not UNSET:
            field_dict["email_credits"] = email_credits
        if log_retention_days is not UNSET:
            field_dict["log_retention_days"] = log_retention_days
        if max_log_retention_days is not UNSET:
            field_dict["max_log_retention_days"] = max_log_retention_days
        if max_incident_retention_days is not UNSET:
            field_dict["max_incident_retention_days"] = max_incident_retention_days
        if max_metrics_retention_days is not UNSET:
            field_dict["max_metrics_retention_days"] = max_metrics_retention_days
        if max_session_timeout_minutes is not UNSET:
            field_dict["max_session_timeout_minutes"] = max_session_timeout_minutes
        if api_rate_limit is not UNSET:
            field_dict["api_rate_limit"] = api_rate_limit
        if max_user_tokens is not UNSET:
            field_dict["max_user_tokens"] = max_user_tokens
        if max_org_tokens is not UNSET:
            field_dict["max_org_tokens"] = max_org_tokens
        if api_access is not UNSET:
            field_dict["api_access"] = api_access
        if custom_dns_servers is not UNSET:
            field_dict["custom_dns_servers"] = custom_dns_servers
        if multi_record_dns is not UNSET:
            field_dict["multi_record_dns"] = multi_record_dns
        if whois_monitoring is not UNSET:
            field_dict["whois_monitoring"] = whois_monitoring
        if ssl_monitoring is not UNSET:
            field_dict["ssl_monitoring"] = ssl_monitoring
        if allow_2fa is not UNSET:
            field_dict["allow_2fa"] = allow_2fa
        if allow_ip_whitelist is not UNSET:
            field_dict["allow_ip_whitelist"] = allow_ip_whitelist
        if allow_custom_branding is not UNSET:
            field_dict["allow_custom_branding"] = allow_custom_branding
        if allow_quiet_hours is not UNSET:
            field_dict["allow_quiet_hours"] = allow_quiet_hours
        if allow_sso is not UNSET:
            field_dict["allow_sso"] = allow_sso
        if price_monthly is not UNSET:
            field_dict["price_monthly"] = price_monthly
        if price_yearly is not UNSET:
            field_dict["price_yearly"] = price_yearly
        if is_active is not UNSET:
            field_dict["is_active"] = is_active
        if is_public is not UNSET:
            field_dict["is_public"] = is_public
        if stripe_price_id is not UNSET:
            field_dict["stripe_price_id"] = stripe_price_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_pagespeed_max_locations(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        pagespeed_max_locations = _parse_pagespeed_max_locations(
            d.pop("pagespeed_max_locations", UNSET)
        )

        def _parse_pagespeed_min_interval(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        pagespeed_min_interval = _parse_pagespeed_min_interval(
            d.pop("pagespeed_min_interval", UNSET)
        )

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_type_(data: object) -> None | PlanType | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                type_type_0 = PlanType(data)

                return type_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PlanType | Unset, data)

        type_ = _parse_type_(d.pop("type", UNSET))

        def _parse_max_checks(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_checks = _parse_max_checks(d.pop("max_checks", UNSET))

        def _parse_max_team_members(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_team_members = _parse_max_team_members(d.pop("max_team_members", UNSET))

        def _parse_max_projects(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_projects = _parse_max_projects(d.pop("max_projects", UNSET))

        def _parse_max_notification_channels(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_notification_channels = _parse_max_notification_channels(
            d.pop("max_notification_channels", UNSET)
        )

        def _parse_min_check_interval(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        min_check_interval = _parse_min_check_interval(
            d.pop("min_check_interval", UNSET)
        )

        def _parse_sms_credits(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        sms_credits = _parse_sms_credits(d.pop("sms_credits", UNSET))

        def _parse_email_credits(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        email_credits = _parse_email_credits(d.pop("email_credits", UNSET))

        def _parse_log_retention_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        log_retention_days = _parse_log_retention_days(
            d.pop("log_retention_days", UNSET)
        )

        def _parse_max_log_retention_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_log_retention_days = _parse_max_log_retention_days(
            d.pop("max_log_retention_days", UNSET)
        )

        def _parse_max_incident_retention_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_incident_retention_days = _parse_max_incident_retention_days(
            d.pop("max_incident_retention_days", UNSET)
        )

        def _parse_max_metrics_retention_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_metrics_retention_days = _parse_max_metrics_retention_days(
            d.pop("max_metrics_retention_days", UNSET)
        )

        def _parse_max_session_timeout_minutes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_session_timeout_minutes = _parse_max_session_timeout_minutes(
            d.pop("max_session_timeout_minutes", UNSET)
        )

        def _parse_api_rate_limit(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        api_rate_limit = _parse_api_rate_limit(d.pop("api_rate_limit", UNSET))

        def _parse_max_user_tokens(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_user_tokens = _parse_max_user_tokens(d.pop("max_user_tokens", UNSET))

        def _parse_max_org_tokens(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_org_tokens = _parse_max_org_tokens(d.pop("max_org_tokens", UNSET))

        def _parse_api_access(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        api_access = _parse_api_access(d.pop("api_access", UNSET))

        def _parse_custom_dns_servers(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        custom_dns_servers = _parse_custom_dns_servers(
            d.pop("custom_dns_servers", UNSET)
        )

        def _parse_multi_record_dns(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        multi_record_dns = _parse_multi_record_dns(d.pop("multi_record_dns", UNSET))

        def _parse_whois_monitoring(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        whois_monitoring = _parse_whois_monitoring(d.pop("whois_monitoring", UNSET))

        def _parse_ssl_monitoring(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        ssl_monitoring = _parse_ssl_monitoring(d.pop("ssl_monitoring", UNSET))

        def _parse_allow_2fa(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        allow_2fa = _parse_allow_2fa(d.pop("allow_2fa", UNSET))

        def _parse_allow_ip_whitelist(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        allow_ip_whitelist = _parse_allow_ip_whitelist(
            d.pop("allow_ip_whitelist", UNSET)
        )

        def _parse_allow_custom_branding(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        allow_custom_branding = _parse_allow_custom_branding(
            d.pop("allow_custom_branding", UNSET)
        )

        def _parse_allow_quiet_hours(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        allow_quiet_hours = _parse_allow_quiet_hours(d.pop("allow_quiet_hours", UNSET))

        def _parse_allow_sso(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        allow_sso = _parse_allow_sso(d.pop("allow_sso", UNSET))

        def _parse_price_monthly(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        price_monthly = _parse_price_monthly(d.pop("price_monthly", UNSET))

        def _parse_price_yearly(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        price_yearly = _parse_price_yearly(d.pop("price_yearly", UNSET))

        def _parse_is_active(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_active = _parse_is_active(d.pop("is_active", UNSET))

        def _parse_is_public(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_public = _parse_is_public(d.pop("is_public", UNSET))

        def _parse_stripe_price_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        stripe_price_id = _parse_stripe_price_id(d.pop("stripe_price_id", UNSET))

        plan_update = cls(
            pagespeed_max_locations=pagespeed_max_locations,
            pagespeed_min_interval=pagespeed_min_interval,
            name=name,
            type_=type_,
            max_checks=max_checks,
            max_team_members=max_team_members,
            max_projects=max_projects,
            max_notification_channels=max_notification_channels,
            min_check_interval=min_check_interval,
            sms_credits=sms_credits,
            email_credits=email_credits,
            log_retention_days=log_retention_days,
            max_log_retention_days=max_log_retention_days,
            max_incident_retention_days=max_incident_retention_days,
            max_metrics_retention_days=max_metrics_retention_days,
            max_session_timeout_minutes=max_session_timeout_minutes,
            api_rate_limit=api_rate_limit,
            max_user_tokens=max_user_tokens,
            max_org_tokens=max_org_tokens,
            api_access=api_access,
            custom_dns_servers=custom_dns_servers,
            multi_record_dns=multi_record_dns,
            whois_monitoring=whois_monitoring,
            ssl_monitoring=ssl_monitoring,
            allow_2fa=allow_2fa,
            allow_ip_whitelist=allow_ip_whitelist,
            allow_custom_branding=allow_custom_branding,
            allow_quiet_hours=allow_quiet_hours,
            allow_sso=allow_sso,
            price_monthly=price_monthly,
            price_yearly=price_yearly,
            is_active=is_active,
            is_public=is_public,
            stripe_price_id=stripe_price_id,
        )

        plan_update.additional_properties = d
        return plan_update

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
