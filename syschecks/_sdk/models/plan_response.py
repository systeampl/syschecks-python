from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.plan_type import PlanType
from ..types import UNSET, Unset

T = TypeVar("T", bound="PlanResponse")


@_attrs_define
class PlanResponse:
    """
    Attributes:
        created_at (str):
        id (int):
        is_active (bool):
        is_public (bool):
        name (str):
        type_ (PlanType):
        allow_2fa (bool | Unset):  Default: False.
        allow_api (bool | Unset):  Default: True.
        allow_custom_branding (bool | Unset):  Default: False.
        allow_escalation_reminders (bool | Unset):  Default: True.
        allow_escalation_webhooks (bool | Unset):  Default: True.
        allow_inbound (bool | Unset):  Default: True.
        allow_incident_integrations (bool | Unset):  Default: True.
        allow_ip_whitelist (bool | Unset):  Default: False.
        allow_oncall_cover_requests (bool | Unset):  Default: True.
        allow_oncall_import (bool | Unset):  Default: True.
        allow_oncall_insights (bool | Unset):  Default: True.
        allow_playbooks (bool | Unset):  Default: True.
        allow_postmortems (bool | Unset):  Default: True.
        allow_quiet_hours (bool | Unset):  Default: True.
        allow_reports (bool | Unset):  Default: True.
        allow_slo (bool | Unset):  Default: True.
        allow_sms_voice (bool | Unset):  Default: False.
        allow_sso (bool | Unset):  Default: False.
        allow_status_pages (bool | Unset):  Default: True.
        allow_warrooms (bool | Unset):  Default: True.
        allow_whatsapp (bool | Unset):  Default: True.
        api_access (bool | Unset):  Default: False.
        api_rate_limit (int | Unset):  Default: 60.
        bot_ua_comparison (bool | Unset):  Default: False.
        custom_dns_servers (bool | Unset):  Default: False.
        custom_domain_enabled (bool | Unset):  Default: False.
        custom_domain_status_pages (bool | Unset):  Default: False.
        email_credits (int | Unset):  Default: 100.
        geo_max_locations (int | Unset):  Default: -1.
        log_retention_days (int | Unset):  Default: 7.
        max_checks (int | Unset):  Default: 20.
        max_escalation_policies (int | Unset):  Default: -1.
        max_escalation_steps (int | Unset):  Default: -1.
        max_escalation_targets_per_policy (int | Unset):  Default: -1.
        max_incident_retention_days (int | Unset):  Default: 90.
        max_layers_per_schedule (int | Unset):  Default: -1.
        max_log_retention_days (int | Unset):  Default: 30.
        max_metrics_keys (int | Unset):  Default: 2.
        max_metrics_retention_days (int | Unset):  Default: 30.
        max_notification_channels (int | Unset):  Default: 3.
        max_oncall_schedules (int | Unset):  Default: -1.
        max_org_tokens (int | Unset):  Default: 5.
        max_participants_per_schedule (int | Unset):  Default: -1.
        max_private_agents (int | Unset):  Default: 0.
        max_projects (int | Unset):  Default: 5.
        max_session_timeout_minutes (int | Unset):  Default: 480.
        max_status_pages (int | Unset):  Default: -1.
        max_team_members (int | Unset):  Default: 3.
        max_user_tokens (int | Unset):  Default: 5.
        min_check_interval (int | Unset):  Default: 60.
        multi_record_dns (bool | Unset):  Default: False.
        pagespeed_max_locations (int | Unset):  Default: 0.
        pagespeed_min_interval (int | Unset):  Default: 86400.
        price_monthly (float | Unset):  Default: 0.0.
        price_yearly (float | Unset):  Default: 0.0.
        sms_credits (int | Unset):  Default: 0.
        sms_enabled (bool | Unset):  Default: False.
        ssl_monitoring (bool | Unset):  Default: True.
        stripe_price_id (None | str | Unset):
        whois_monitoring (bool | Unset):  Default: False.
    """

    created_at: str
    id: int
    is_active: bool
    is_public: bool
    name: str
    type_: PlanType
    allow_2fa: bool | Unset = False
    allow_api: bool | Unset = True
    allow_custom_branding: bool | Unset = False
    allow_escalation_reminders: bool | Unset = True
    allow_escalation_webhooks: bool | Unset = True
    allow_inbound: bool | Unset = True
    allow_incident_integrations: bool | Unset = True
    allow_ip_whitelist: bool | Unset = False
    allow_oncall_cover_requests: bool | Unset = True
    allow_oncall_import: bool | Unset = True
    allow_oncall_insights: bool | Unset = True
    allow_playbooks: bool | Unset = True
    allow_postmortems: bool | Unset = True
    allow_quiet_hours: bool | Unset = True
    allow_reports: bool | Unset = True
    allow_slo: bool | Unset = True
    allow_sms_voice: bool | Unset = False
    allow_sso: bool | Unset = False
    allow_status_pages: bool | Unset = True
    allow_warrooms: bool | Unset = True
    allow_whatsapp: bool | Unset = True
    api_access: bool | Unset = False
    api_rate_limit: int | Unset = 60
    bot_ua_comparison: bool | Unset = False
    custom_dns_servers: bool | Unset = False
    custom_domain_enabled: bool | Unset = False
    custom_domain_status_pages: bool | Unset = False
    email_credits: int | Unset = 100
    geo_max_locations: int | Unset = -1
    log_retention_days: int | Unset = 7
    max_checks: int | Unset = 20
    max_escalation_policies: int | Unset = -1
    max_escalation_steps: int | Unset = -1
    max_escalation_targets_per_policy: int | Unset = -1
    max_incident_retention_days: int | Unset = 90
    max_layers_per_schedule: int | Unset = -1
    max_log_retention_days: int | Unset = 30
    max_metrics_keys: int | Unset = 2
    max_metrics_retention_days: int | Unset = 30
    max_notification_channels: int | Unset = 3
    max_oncall_schedules: int | Unset = -1
    max_org_tokens: int | Unset = 5
    max_participants_per_schedule: int | Unset = -1
    max_private_agents: int | Unset = 0
    max_projects: int | Unset = 5
    max_session_timeout_minutes: int | Unset = 480
    max_status_pages: int | Unset = -1
    max_team_members: int | Unset = 3
    max_user_tokens: int | Unset = 5
    min_check_interval: int | Unset = 60
    multi_record_dns: bool | Unset = False
    pagespeed_max_locations: int | Unset = 0
    pagespeed_min_interval: int | Unset = 86400
    price_monthly: float | Unset = 0.0
    price_yearly: float | Unset = 0.0
    sms_credits: int | Unset = 0
    sms_enabled: bool | Unset = False
    ssl_monitoring: bool | Unset = True
    stripe_price_id: None | str | Unset = UNSET
    whois_monitoring: bool | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        created_at = self.created_at

        id = self.id

        is_active = self.is_active

        is_public = self.is_public

        name = self.name

        type_ = self.type_.value

        allow_2fa = self.allow_2fa

        allow_api = self.allow_api

        allow_custom_branding = self.allow_custom_branding

        allow_escalation_reminders = self.allow_escalation_reminders

        allow_escalation_webhooks = self.allow_escalation_webhooks

        allow_inbound = self.allow_inbound

        allow_incident_integrations = self.allow_incident_integrations

        allow_ip_whitelist = self.allow_ip_whitelist

        allow_oncall_cover_requests = self.allow_oncall_cover_requests

        allow_oncall_import = self.allow_oncall_import

        allow_oncall_insights = self.allow_oncall_insights

        allow_playbooks = self.allow_playbooks

        allow_postmortems = self.allow_postmortems

        allow_quiet_hours = self.allow_quiet_hours

        allow_reports = self.allow_reports

        allow_slo = self.allow_slo

        allow_sms_voice = self.allow_sms_voice

        allow_sso = self.allow_sso

        allow_status_pages = self.allow_status_pages

        allow_warrooms = self.allow_warrooms

        allow_whatsapp = self.allow_whatsapp

        api_access = self.api_access

        api_rate_limit = self.api_rate_limit

        bot_ua_comparison = self.bot_ua_comparison

        custom_dns_servers = self.custom_dns_servers

        custom_domain_enabled = self.custom_domain_enabled

        custom_domain_status_pages = self.custom_domain_status_pages

        email_credits = self.email_credits

        geo_max_locations = self.geo_max_locations

        log_retention_days = self.log_retention_days

        max_checks = self.max_checks

        max_escalation_policies = self.max_escalation_policies

        max_escalation_steps = self.max_escalation_steps

        max_escalation_targets_per_policy = self.max_escalation_targets_per_policy

        max_incident_retention_days = self.max_incident_retention_days

        max_layers_per_schedule = self.max_layers_per_schedule

        max_log_retention_days = self.max_log_retention_days

        max_metrics_keys = self.max_metrics_keys

        max_metrics_retention_days = self.max_metrics_retention_days

        max_notification_channels = self.max_notification_channels

        max_oncall_schedules = self.max_oncall_schedules

        max_org_tokens = self.max_org_tokens

        max_participants_per_schedule = self.max_participants_per_schedule

        max_private_agents = self.max_private_agents

        max_projects = self.max_projects

        max_session_timeout_minutes = self.max_session_timeout_minutes

        max_status_pages = self.max_status_pages

        max_team_members = self.max_team_members

        max_user_tokens = self.max_user_tokens

        min_check_interval = self.min_check_interval

        multi_record_dns = self.multi_record_dns

        pagespeed_max_locations = self.pagespeed_max_locations

        pagespeed_min_interval = self.pagespeed_min_interval

        price_monthly = self.price_monthly

        price_yearly = self.price_yearly

        sms_credits = self.sms_credits

        sms_enabled = self.sms_enabled

        ssl_monitoring = self.ssl_monitoring

        stripe_price_id: None | str | Unset
        if isinstance(self.stripe_price_id, Unset):
            stripe_price_id = UNSET
        else:
            stripe_price_id = self.stripe_price_id

        whois_monitoring = self.whois_monitoring

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "created_at": created_at,
                "id": id,
                "is_active": is_active,
                "is_public": is_public,
                "name": name,
                "type": type_,
            }
        )
        if allow_2fa is not UNSET:
            field_dict["allow_2fa"] = allow_2fa
        if allow_api is not UNSET:
            field_dict["allow_api"] = allow_api
        if allow_custom_branding is not UNSET:
            field_dict["allow_custom_branding"] = allow_custom_branding
        if allow_escalation_reminders is not UNSET:
            field_dict["allow_escalation_reminders"] = allow_escalation_reminders
        if allow_escalation_webhooks is not UNSET:
            field_dict["allow_escalation_webhooks"] = allow_escalation_webhooks
        if allow_inbound is not UNSET:
            field_dict["allow_inbound"] = allow_inbound
        if allow_incident_integrations is not UNSET:
            field_dict["allow_incident_integrations"] = allow_incident_integrations
        if allow_ip_whitelist is not UNSET:
            field_dict["allow_ip_whitelist"] = allow_ip_whitelist
        if allow_oncall_cover_requests is not UNSET:
            field_dict["allow_oncall_cover_requests"] = allow_oncall_cover_requests
        if allow_oncall_import is not UNSET:
            field_dict["allow_oncall_import"] = allow_oncall_import
        if allow_oncall_insights is not UNSET:
            field_dict["allow_oncall_insights"] = allow_oncall_insights
        if allow_playbooks is not UNSET:
            field_dict["allow_playbooks"] = allow_playbooks
        if allow_postmortems is not UNSET:
            field_dict["allow_postmortems"] = allow_postmortems
        if allow_quiet_hours is not UNSET:
            field_dict["allow_quiet_hours"] = allow_quiet_hours
        if allow_reports is not UNSET:
            field_dict["allow_reports"] = allow_reports
        if allow_slo is not UNSET:
            field_dict["allow_slo"] = allow_slo
        if allow_sms_voice is not UNSET:
            field_dict["allow_sms_voice"] = allow_sms_voice
        if allow_sso is not UNSET:
            field_dict["allow_sso"] = allow_sso
        if allow_status_pages is not UNSET:
            field_dict["allow_status_pages"] = allow_status_pages
        if allow_warrooms is not UNSET:
            field_dict["allow_warrooms"] = allow_warrooms
        if allow_whatsapp is not UNSET:
            field_dict["allow_whatsapp"] = allow_whatsapp
        if api_access is not UNSET:
            field_dict["api_access"] = api_access
        if api_rate_limit is not UNSET:
            field_dict["api_rate_limit"] = api_rate_limit
        if bot_ua_comparison is not UNSET:
            field_dict["bot_ua_comparison"] = bot_ua_comparison
        if custom_dns_servers is not UNSET:
            field_dict["custom_dns_servers"] = custom_dns_servers
        if custom_domain_enabled is not UNSET:
            field_dict["custom_domain_enabled"] = custom_domain_enabled
        if custom_domain_status_pages is not UNSET:
            field_dict["custom_domain_status_pages"] = custom_domain_status_pages
        if email_credits is not UNSET:
            field_dict["email_credits"] = email_credits
        if geo_max_locations is not UNSET:
            field_dict["geo_max_locations"] = geo_max_locations
        if log_retention_days is not UNSET:
            field_dict["log_retention_days"] = log_retention_days
        if max_checks is not UNSET:
            field_dict["max_checks"] = max_checks
        if max_escalation_policies is not UNSET:
            field_dict["max_escalation_policies"] = max_escalation_policies
        if max_escalation_steps is not UNSET:
            field_dict["max_escalation_steps"] = max_escalation_steps
        if max_escalation_targets_per_policy is not UNSET:
            field_dict["max_escalation_targets_per_policy"] = (
                max_escalation_targets_per_policy
            )
        if max_incident_retention_days is not UNSET:
            field_dict["max_incident_retention_days"] = max_incident_retention_days
        if max_layers_per_schedule is not UNSET:
            field_dict["max_layers_per_schedule"] = max_layers_per_schedule
        if max_log_retention_days is not UNSET:
            field_dict["max_log_retention_days"] = max_log_retention_days
        if max_metrics_keys is not UNSET:
            field_dict["max_metrics_keys"] = max_metrics_keys
        if max_metrics_retention_days is not UNSET:
            field_dict["max_metrics_retention_days"] = max_metrics_retention_days
        if max_notification_channels is not UNSET:
            field_dict["max_notification_channels"] = max_notification_channels
        if max_oncall_schedules is not UNSET:
            field_dict["max_oncall_schedules"] = max_oncall_schedules
        if max_org_tokens is not UNSET:
            field_dict["max_org_tokens"] = max_org_tokens
        if max_participants_per_schedule is not UNSET:
            field_dict["max_participants_per_schedule"] = max_participants_per_schedule
        if max_private_agents is not UNSET:
            field_dict["max_private_agents"] = max_private_agents
        if max_projects is not UNSET:
            field_dict["max_projects"] = max_projects
        if max_session_timeout_minutes is not UNSET:
            field_dict["max_session_timeout_minutes"] = max_session_timeout_minutes
        if max_status_pages is not UNSET:
            field_dict["max_status_pages"] = max_status_pages
        if max_team_members is not UNSET:
            field_dict["max_team_members"] = max_team_members
        if max_user_tokens is not UNSET:
            field_dict["max_user_tokens"] = max_user_tokens
        if min_check_interval is not UNSET:
            field_dict["min_check_interval"] = min_check_interval
        if multi_record_dns is not UNSET:
            field_dict["multi_record_dns"] = multi_record_dns
        if pagespeed_max_locations is not UNSET:
            field_dict["pagespeed_max_locations"] = pagespeed_max_locations
        if pagespeed_min_interval is not UNSET:
            field_dict["pagespeed_min_interval"] = pagespeed_min_interval
        if price_monthly is not UNSET:
            field_dict["price_monthly"] = price_monthly
        if price_yearly is not UNSET:
            field_dict["price_yearly"] = price_yearly
        if sms_credits is not UNSET:
            field_dict["sms_credits"] = sms_credits
        if sms_enabled is not UNSET:
            field_dict["sms_enabled"] = sms_enabled
        if ssl_monitoring is not UNSET:
            field_dict["ssl_monitoring"] = ssl_monitoring
        if stripe_price_id is not UNSET:
            field_dict["stripe_price_id"] = stripe_price_id
        if whois_monitoring is not UNSET:
            field_dict["whois_monitoring"] = whois_monitoring

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        created_at = d.pop("created_at")

        id = d.pop("id")

        is_active = d.pop("is_active")

        is_public = d.pop("is_public")

        name = d.pop("name")

        type_ = PlanType(d.pop("type"))

        allow_2fa = d.pop("allow_2fa", UNSET)

        allow_api = d.pop("allow_api", UNSET)

        allow_custom_branding = d.pop("allow_custom_branding", UNSET)

        allow_escalation_reminders = d.pop("allow_escalation_reminders", UNSET)

        allow_escalation_webhooks = d.pop("allow_escalation_webhooks", UNSET)

        allow_inbound = d.pop("allow_inbound", UNSET)

        allow_incident_integrations = d.pop("allow_incident_integrations", UNSET)

        allow_ip_whitelist = d.pop("allow_ip_whitelist", UNSET)

        allow_oncall_cover_requests = d.pop("allow_oncall_cover_requests", UNSET)

        allow_oncall_import = d.pop("allow_oncall_import", UNSET)

        allow_oncall_insights = d.pop("allow_oncall_insights", UNSET)

        allow_playbooks = d.pop("allow_playbooks", UNSET)

        allow_postmortems = d.pop("allow_postmortems", UNSET)

        allow_quiet_hours = d.pop("allow_quiet_hours", UNSET)

        allow_reports = d.pop("allow_reports", UNSET)

        allow_slo = d.pop("allow_slo", UNSET)

        allow_sms_voice = d.pop("allow_sms_voice", UNSET)

        allow_sso = d.pop("allow_sso", UNSET)

        allow_status_pages = d.pop("allow_status_pages", UNSET)

        allow_warrooms = d.pop("allow_warrooms", UNSET)

        allow_whatsapp = d.pop("allow_whatsapp", UNSET)

        api_access = d.pop("api_access", UNSET)

        api_rate_limit = d.pop("api_rate_limit", UNSET)

        bot_ua_comparison = d.pop("bot_ua_comparison", UNSET)

        custom_dns_servers = d.pop("custom_dns_servers", UNSET)

        custom_domain_enabled = d.pop("custom_domain_enabled", UNSET)

        custom_domain_status_pages = d.pop("custom_domain_status_pages", UNSET)

        email_credits = d.pop("email_credits", UNSET)

        geo_max_locations = d.pop("geo_max_locations", UNSET)

        log_retention_days = d.pop("log_retention_days", UNSET)

        max_checks = d.pop("max_checks", UNSET)

        max_escalation_policies = d.pop("max_escalation_policies", UNSET)

        max_escalation_steps = d.pop("max_escalation_steps", UNSET)

        max_escalation_targets_per_policy = d.pop(
            "max_escalation_targets_per_policy", UNSET
        )

        max_incident_retention_days = d.pop("max_incident_retention_days", UNSET)

        max_layers_per_schedule = d.pop("max_layers_per_schedule", UNSET)

        max_log_retention_days = d.pop("max_log_retention_days", UNSET)

        max_metrics_keys = d.pop("max_metrics_keys", UNSET)

        max_metrics_retention_days = d.pop("max_metrics_retention_days", UNSET)

        max_notification_channels = d.pop("max_notification_channels", UNSET)

        max_oncall_schedules = d.pop("max_oncall_schedules", UNSET)

        max_org_tokens = d.pop("max_org_tokens", UNSET)

        max_participants_per_schedule = d.pop("max_participants_per_schedule", UNSET)

        max_private_agents = d.pop("max_private_agents", UNSET)

        max_projects = d.pop("max_projects", UNSET)

        max_session_timeout_minutes = d.pop("max_session_timeout_minutes", UNSET)

        max_status_pages = d.pop("max_status_pages", UNSET)

        max_team_members = d.pop("max_team_members", UNSET)

        max_user_tokens = d.pop("max_user_tokens", UNSET)

        min_check_interval = d.pop("min_check_interval", UNSET)

        multi_record_dns = d.pop("multi_record_dns", UNSET)

        pagespeed_max_locations = d.pop("pagespeed_max_locations", UNSET)

        pagespeed_min_interval = d.pop("pagespeed_min_interval", UNSET)

        price_monthly = d.pop("price_monthly", UNSET)

        price_yearly = d.pop("price_yearly", UNSET)

        sms_credits = d.pop("sms_credits", UNSET)

        sms_enabled = d.pop("sms_enabled", UNSET)

        ssl_monitoring = d.pop("ssl_monitoring", UNSET)

        def _parse_stripe_price_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        stripe_price_id = _parse_stripe_price_id(d.pop("stripe_price_id", UNSET))

        whois_monitoring = d.pop("whois_monitoring", UNSET)

        plan_response = cls(
            created_at=created_at,
            id=id,
            is_active=is_active,
            is_public=is_public,
            name=name,
            type_=type_,
            allow_2fa=allow_2fa,
            allow_api=allow_api,
            allow_custom_branding=allow_custom_branding,
            allow_escalation_reminders=allow_escalation_reminders,
            allow_escalation_webhooks=allow_escalation_webhooks,
            allow_inbound=allow_inbound,
            allow_incident_integrations=allow_incident_integrations,
            allow_ip_whitelist=allow_ip_whitelist,
            allow_oncall_cover_requests=allow_oncall_cover_requests,
            allow_oncall_import=allow_oncall_import,
            allow_oncall_insights=allow_oncall_insights,
            allow_playbooks=allow_playbooks,
            allow_postmortems=allow_postmortems,
            allow_quiet_hours=allow_quiet_hours,
            allow_reports=allow_reports,
            allow_slo=allow_slo,
            allow_sms_voice=allow_sms_voice,
            allow_sso=allow_sso,
            allow_status_pages=allow_status_pages,
            allow_warrooms=allow_warrooms,
            allow_whatsapp=allow_whatsapp,
            api_access=api_access,
            api_rate_limit=api_rate_limit,
            bot_ua_comparison=bot_ua_comparison,
            custom_dns_servers=custom_dns_servers,
            custom_domain_enabled=custom_domain_enabled,
            custom_domain_status_pages=custom_domain_status_pages,
            email_credits=email_credits,
            geo_max_locations=geo_max_locations,
            log_retention_days=log_retention_days,
            max_checks=max_checks,
            max_escalation_policies=max_escalation_policies,
            max_escalation_steps=max_escalation_steps,
            max_escalation_targets_per_policy=max_escalation_targets_per_policy,
            max_incident_retention_days=max_incident_retention_days,
            max_layers_per_schedule=max_layers_per_schedule,
            max_log_retention_days=max_log_retention_days,
            max_metrics_keys=max_metrics_keys,
            max_metrics_retention_days=max_metrics_retention_days,
            max_notification_channels=max_notification_channels,
            max_oncall_schedules=max_oncall_schedules,
            max_org_tokens=max_org_tokens,
            max_participants_per_schedule=max_participants_per_schedule,
            max_private_agents=max_private_agents,
            max_projects=max_projects,
            max_session_timeout_minutes=max_session_timeout_minutes,
            max_status_pages=max_status_pages,
            max_team_members=max_team_members,
            max_user_tokens=max_user_tokens,
            min_check_interval=min_check_interval,
            multi_record_dns=multi_record_dns,
            pagespeed_max_locations=pagespeed_max_locations,
            pagespeed_min_interval=pagespeed_min_interval,
            price_monthly=price_monthly,
            price_yearly=price_yearly,
            sms_credits=sms_credits,
            sms_enabled=sms_enabled,
            ssl_monitoring=ssl_monitoring,
            stripe_price_id=stripe_price_id,
            whois_monitoring=whois_monitoring,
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
