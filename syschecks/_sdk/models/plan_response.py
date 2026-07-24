from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse
from typing_extensions import Self

from ..models.plan_type import PlanType
from ..types import UNSET, Unset

T = TypeVar("T", bound="PlanResponse")


@_attrs_define
class PlanResponse:
    """
    Attributes:
        name (str):
        type_ (PlanType):
        is_public (bool):
        id (int):
        is_active (bool):
        created_at (datetime.datetime):
        pagespeed_max_locations (int | Unset):  Default: 0.
        pagespeed_min_interval (int | Unset):  Default: 86400.
        max_checks (int | Unset):  Default: 20.
        max_team_members (int | Unset):  Default: 3.
        max_projects (int | Unset):  Default: 5.
        max_notification_channels (int | Unset):  Default: 3.
        min_check_interval (int | Unset):  Default: 60.
        sms_credits (int | Unset):  Default: 0.
        email_credits (int | Unset):  Default: 100.
        log_retention_days (int | Unset):  Default: 7.
        max_log_retention_days (int | Unset):  Default: 30.
        max_incident_retention_days (int | Unset):  Default: 90.
        max_metrics_retention_days (int | Unset):  Default: 30.
        max_session_timeout_minutes (int | Unset):  Default: 480.
        api_rate_limit (int | Unset):  Default: 60.
        max_user_tokens (int | Unset):  Default: 5.
        max_org_tokens (int | Unset):  Default: 5.
        api_access (bool | Unset):  Default: False.
        custom_dns_servers (bool | Unset):  Default: False.
        multi_record_dns (bool | Unset):  Default: False.
        whois_monitoring (bool | Unset):  Default: False.
        ssl_monitoring (bool | Unset):  Default: True.
        allow_2fa (bool | Unset):  Default: False.
        allow_ip_whitelist (bool | Unset):  Default: False.
        allow_custom_branding (bool | Unset):  Default: False.
        allow_quiet_hours (bool | Unset):  Default: True.
        allow_sso (bool | Unset):  Default: False.
        price_monthly (float | Unset):  Default: 0.0.
        price_yearly (float | Unset):  Default: 0.0.
        stripe_price_id (None | str | Unset):
    """

    name: str
    type_: PlanType
    is_public: bool
    id: int
    is_active: bool
    created_at: datetime.datetime
    pagespeed_max_locations: int | Unset = 0
    pagespeed_min_interval: int | Unset = 86400
    max_checks: int | Unset = 20
    max_team_members: int | Unset = 3
    max_projects: int | Unset = 5
    max_notification_channels: int | Unset = 3
    min_check_interval: int | Unset = 60
    sms_credits: int | Unset = 0
    email_credits: int | Unset = 100
    log_retention_days: int | Unset = 7
    max_log_retention_days: int | Unset = 30
    max_incident_retention_days: int | Unset = 90
    max_metrics_retention_days: int | Unset = 30
    max_session_timeout_minutes: int | Unset = 480
    api_rate_limit: int | Unset = 60
    max_user_tokens: int | Unset = 5
    max_org_tokens: int | Unset = 5
    api_access: bool | Unset = False
    custom_dns_servers: bool | Unset = False
    multi_record_dns: bool | Unset = False
    whois_monitoring: bool | Unset = False
    ssl_monitoring: bool | Unset = True
    allow_2fa: bool | Unset = False
    allow_ip_whitelist: bool | Unset = False
    allow_custom_branding: bool | Unset = False
    allow_quiet_hours: bool | Unset = True
    allow_sso: bool | Unset = False
    price_monthly: float | Unset = 0.0
    price_yearly: float | Unset = 0.0
    stripe_price_id: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        type_ = self.type_.value

        is_public = self.is_public

        id = self.id

        is_active = self.is_active

        created_at = self.created_at.isoformat()

        pagespeed_max_locations = self.pagespeed_max_locations

        pagespeed_min_interval = self.pagespeed_min_interval

        max_checks = self.max_checks

        max_team_members = self.max_team_members

        max_projects = self.max_projects

        max_notification_channels = self.max_notification_channels

        min_check_interval = self.min_check_interval

        sms_credits = self.sms_credits

        email_credits = self.email_credits

        log_retention_days = self.log_retention_days

        max_log_retention_days = self.max_log_retention_days

        max_incident_retention_days = self.max_incident_retention_days

        max_metrics_retention_days = self.max_metrics_retention_days

        max_session_timeout_minutes = self.max_session_timeout_minutes

        api_rate_limit = self.api_rate_limit

        max_user_tokens = self.max_user_tokens

        max_org_tokens = self.max_org_tokens

        api_access = self.api_access

        custom_dns_servers = self.custom_dns_servers

        multi_record_dns = self.multi_record_dns

        whois_monitoring = self.whois_monitoring

        ssl_monitoring = self.ssl_monitoring

        allow_2fa = self.allow_2fa

        allow_ip_whitelist = self.allow_ip_whitelist

        allow_custom_branding = self.allow_custom_branding

        allow_quiet_hours = self.allow_quiet_hours

        allow_sso = self.allow_sso

        price_monthly = self.price_monthly

        price_yearly = self.price_yearly

        stripe_price_id: None | str | Unset
        if isinstance(self.stripe_price_id, Unset):
            stripe_price_id = UNSET
        else:
            stripe_price_id = self.stripe_price_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "type": type_,
                "is_public": is_public,
                "id": id,
                "is_active": is_active,
                "created_at": created_at,
            }
        )
        if pagespeed_max_locations is not UNSET:
            field_dict["pagespeed_max_locations"] = pagespeed_max_locations
        if pagespeed_min_interval is not UNSET:
            field_dict["pagespeed_min_interval"] = pagespeed_min_interval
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
        if stripe_price_id is not UNSET:
            field_dict["stripe_price_id"] = stripe_price_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        name = d.pop("name")

        type_ = PlanType(d.pop("type"))

        is_public = d.pop("is_public")

        id = d.pop("id")

        is_active = d.pop("is_active")

        created_at = isoparse(d.pop("created_at"))

        pagespeed_max_locations = d.pop("pagespeed_max_locations", UNSET)

        pagespeed_min_interval = d.pop("pagespeed_min_interval", UNSET)

        max_checks = d.pop("max_checks", UNSET)

        max_team_members = d.pop("max_team_members", UNSET)

        max_projects = d.pop("max_projects", UNSET)

        max_notification_channels = d.pop("max_notification_channels", UNSET)

        min_check_interval = d.pop("min_check_interval", UNSET)

        sms_credits = d.pop("sms_credits", UNSET)

        email_credits = d.pop("email_credits", UNSET)

        log_retention_days = d.pop("log_retention_days", UNSET)

        max_log_retention_days = d.pop("max_log_retention_days", UNSET)

        max_incident_retention_days = d.pop("max_incident_retention_days", UNSET)

        max_metrics_retention_days = d.pop("max_metrics_retention_days", UNSET)

        max_session_timeout_minutes = d.pop("max_session_timeout_minutes", UNSET)

        api_rate_limit = d.pop("api_rate_limit", UNSET)

        max_user_tokens = d.pop("max_user_tokens", UNSET)

        max_org_tokens = d.pop("max_org_tokens", UNSET)

        api_access = d.pop("api_access", UNSET)

        custom_dns_servers = d.pop("custom_dns_servers", UNSET)

        multi_record_dns = d.pop("multi_record_dns", UNSET)

        whois_monitoring = d.pop("whois_monitoring", UNSET)

        ssl_monitoring = d.pop("ssl_monitoring", UNSET)

        allow_2fa = d.pop("allow_2fa", UNSET)

        allow_ip_whitelist = d.pop("allow_ip_whitelist", UNSET)

        allow_custom_branding = d.pop("allow_custom_branding", UNSET)

        allow_quiet_hours = d.pop("allow_quiet_hours", UNSET)

        allow_sso = d.pop("allow_sso", UNSET)

        price_monthly = d.pop("price_monthly", UNSET)

        price_yearly = d.pop("price_yearly", UNSET)

        def _parse_stripe_price_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        stripe_price_id = _parse_stripe_price_id(d.pop("stripe_price_id", UNSET))

        plan_response = cls(
            name=name,
            type_=type_,
            is_public=is_public,
            id=id,
            is_active=is_active,
            created_at=created_at,
            pagespeed_max_locations=pagespeed_max_locations,
            pagespeed_min_interval=pagespeed_min_interval,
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
            stripe_price_id=stripe_price_id,
        )

        plan_response.additional_properties = d
        return plan_response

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
