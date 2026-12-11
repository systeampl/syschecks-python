from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.organization_settings_response_webhook_default_headers_type_0 import (
        OrganizationSettingsResponseWebhookDefaultHeadersType0,
    )


T = TypeVar("T", bound="OrganizationSettingsResponse")


@_attrs_define
class OrganizationSettingsResponse:
    """Response schema for organization settings.

    Attributes:
        created_at (str):
        id (int):
        organization_id (int):
        updated_at (str):
        alert_aggregation_minutes (int | None | Unset):  Default: 0.
        alert_delay_seconds (int | None | Unset):  Default: 0.
        allowed_ip_ranges (list[str] | None | Unset):
        allowed_sso_providers (list[str] | None | Unset):
        api_rate_limit (int | None | Unset):  Default: 60.
        auto_pause_after_failures (int | None | Unset):  Default: 0.
        custom_css (None | str | Unset):
        date_format (None | str | Unset):  Default: 'DD/MM/YYYY'.
        default_check_interval (int | None | Unset):  Default: 60.
        default_grace_period (int | None | Unset):  Default: 60.
        default_member_role (None | str | Unset):  Default: 'MEMBER'.
        default_notification_channels (list[int] | None | Unset):
        default_slo_target (float | None | Unset):  Default: 99.9.
        default_slo_window_days (int | None | Unset):  Default: 30.
        default_timeout (int | None | Unset):  Default: 30.
        domain_expiry_warning_days (int | None | Unset):  Default: 30.
        effective_incident_retention_days (int | None | Unset):
        effective_metrics_retention_days (int | None | Unset):
        favicon_url (None | str | Unset):
        incident_retention_days (int | None | Unset):
        invitation_expiry_days (int | None | Unset):  Default: 7.
        log_retention_days (int | None | Unset):  Default: 30.
        logo_url (None | str | Unset):
        members_can_create_checks (bool | None | Unset):  Default: True.
        members_can_manage_channels (bool | None | Unset):  Default: False.
        metrics_retention_days (int | None | Unset):
        primary_color (None | str | Unset):  Default: '#3b82f6'.
        quiet_hours_channels (list[int] | None | Unset):
        quiet_hours_enabled (bool | None | Unset):  Default: False.
        quiet_hours_end (None | str | Unset):
        quiet_hours_start (None | str | Unset):
        require_2fa (bool | None | Unset):  Default: False.
        require_sso (bool | None | Unset):  Default: False.
        session_timeout_minutes (int | None | Unset):
        slo_exclude_maintenance (bool | None | Unset):  Default: False.
        ssl_expiry_warning_days (int | None | Unset):  Default: 30.
        sso_auto_provision (bool | None | Unset):  Default: False.
        sso_default_role (None | str | Unset):  Default: 'MEMBER'.
        sso_jit_provisioning (bool | None | Unset):  Default: False.
        time_format (None | str | Unset):  Default: '24h'.
        timezone (None | str | Unset):  Default: 'UTC'.
        uptime_exclude_maintenance (bool | None | Unset):  Default: True.
        viewers_can_see_logs (bool | None | Unset):  Default: False.
        warroom_auto_delay_minutes (int | None | Unset):
        warroom_auto_enabled (bool | None | Unset):
        warroom_auto_notify_oncall (bool | None | Unset):
        warroom_default_call_provider (None | str | Unset):
        warroom_default_provider (None | str | Unset):
        warroom_discord_bot_token_masked (None | str | Unset):
        warroom_discord_category_id (None | str | Unset):
        warroom_discord_guild_id (None | str | Unset):
        warroom_google_credentials_masked (None | str | Unset):
        warroom_google_impersonate_email (None | str | Unset):
        warroom_jitsi_base_url (None | str | Unset):
        warroom_msteams_client_id (None | str | Unset):
        warroom_msteams_client_secret_masked (None | str | Unset):
        warroom_msteams_organizer_user_id (None | str | Unset):
        warroom_msteams_tenant_id (None | str | Unset):
        warroom_slack_bot_token_masked (None | str | Unset):
        warroom_zoom_account_id (None | str | Unset):
        warroom_zoom_client_id (None | str | Unset):
        warroom_zoom_client_secret_masked (None | str | Unset):
        webhook_default_headers (None | OrganizationSettingsResponseWebhookDefaultHeadersType0 | Unset):
        webhook_retry_count (int | None | Unset):  Default: 3.
        webhook_timeout_seconds (int | None | Unset):  Default: 30.
        week_start (None | str | Unset):  Default: 'monday'.
    """

    created_at: str
    id: int
    organization_id: int
    updated_at: str
    alert_aggregation_minutes: int | None | Unset = 0
    alert_delay_seconds: int | None | Unset = 0
    allowed_ip_ranges: list[str] | None | Unset = UNSET
    allowed_sso_providers: list[str] | None | Unset = UNSET
    api_rate_limit: int | None | Unset = 60
    auto_pause_after_failures: int | None | Unset = 0
    custom_css: None | str | Unset = UNSET
    date_format: None | str | Unset = "DD/MM/YYYY"
    default_check_interval: int | None | Unset = 60
    default_grace_period: int | None | Unset = 60
    default_member_role: None | str | Unset = "MEMBER"
    default_notification_channels: list[int] | None | Unset = UNSET
    default_slo_target: float | None | Unset = 99.9
    default_slo_window_days: int | None | Unset = 30
    default_timeout: int | None | Unset = 30
    domain_expiry_warning_days: int | None | Unset = 30
    effective_incident_retention_days: int | None | Unset = UNSET
    effective_metrics_retention_days: int | None | Unset = UNSET
    favicon_url: None | str | Unset = UNSET
    incident_retention_days: int | None | Unset = UNSET
    invitation_expiry_days: int | None | Unset = 7
    log_retention_days: int | None | Unset = 30
    logo_url: None | str | Unset = UNSET
    members_can_create_checks: bool | None | Unset = True
    members_can_manage_channels: bool | None | Unset = False
    metrics_retention_days: int | None | Unset = UNSET
    primary_color: None | str | Unset = "#3b82f6"
    quiet_hours_channels: list[int] | None | Unset = UNSET
    quiet_hours_enabled: bool | None | Unset = False
    quiet_hours_end: None | str | Unset = UNSET
    quiet_hours_start: None | str | Unset = UNSET
    require_2fa: bool | None | Unset = False
    require_sso: bool | None | Unset = False
    session_timeout_minutes: int | None | Unset = UNSET
    slo_exclude_maintenance: bool | None | Unset = False
    ssl_expiry_warning_days: int | None | Unset = 30
    sso_auto_provision: bool | None | Unset = False
    sso_default_role: None | str | Unset = "MEMBER"
    sso_jit_provisioning: bool | None | Unset = False
    time_format: None | str | Unset = "24h"
    timezone: None | str | Unset = "UTC"
    uptime_exclude_maintenance: bool | None | Unset = True
    viewers_can_see_logs: bool | None | Unset = False
    warroom_auto_delay_minutes: int | None | Unset = UNSET
    warroom_auto_enabled: bool | None | Unset = UNSET
    warroom_auto_notify_oncall: bool | None | Unset = UNSET
    warroom_default_call_provider: None | str | Unset = UNSET
    warroom_default_provider: None | str | Unset = UNSET
    warroom_discord_bot_token_masked: None | str | Unset = UNSET
    warroom_discord_category_id: None | str | Unset = UNSET
    warroom_discord_guild_id: None | str | Unset = UNSET
    warroom_google_credentials_masked: None | str | Unset = UNSET
    warroom_google_impersonate_email: None | str | Unset = UNSET
    warroom_jitsi_base_url: None | str | Unset = UNSET
    warroom_msteams_client_id: None | str | Unset = UNSET
    warroom_msteams_client_secret_masked: None | str | Unset = UNSET
    warroom_msteams_organizer_user_id: None | str | Unset = UNSET
    warroom_msteams_tenant_id: None | str | Unset = UNSET
    warroom_slack_bot_token_masked: None | str | Unset = UNSET
    warroom_zoom_account_id: None | str | Unset = UNSET
    warroom_zoom_client_id: None | str | Unset = UNSET
    warroom_zoom_client_secret_masked: None | str | Unset = UNSET
    webhook_default_headers: (
        None | OrganizationSettingsResponseWebhookDefaultHeadersType0 | Unset
    ) = UNSET
    webhook_retry_count: int | None | Unset = 3
    webhook_timeout_seconds: int | None | Unset = 30
    week_start: None | str | Unset = "monday"
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.organization_settings_response_webhook_default_headers_type_0 import (
            OrganizationSettingsResponseWebhookDefaultHeadersType0,
        )

        created_at = self.created_at

        id = self.id

        organization_id = self.organization_id

        updated_at = self.updated_at

        alert_aggregation_minutes: int | None | Unset
        if isinstance(self.alert_aggregation_minutes, Unset):
            alert_aggregation_minutes = UNSET
        else:
            alert_aggregation_minutes = self.alert_aggregation_minutes

        alert_delay_seconds: int | None | Unset
        if isinstance(self.alert_delay_seconds, Unset):
            alert_delay_seconds = UNSET
        else:
            alert_delay_seconds = self.alert_delay_seconds

        allowed_ip_ranges: list[str] | None | Unset
        if isinstance(self.allowed_ip_ranges, Unset):
            allowed_ip_ranges = UNSET
        elif isinstance(self.allowed_ip_ranges, list):
            allowed_ip_ranges = self.allowed_ip_ranges

        else:
            allowed_ip_ranges = self.allowed_ip_ranges

        allowed_sso_providers: list[str] | None | Unset
        if isinstance(self.allowed_sso_providers, Unset):
            allowed_sso_providers = UNSET
        elif isinstance(self.allowed_sso_providers, list):
            allowed_sso_providers = self.allowed_sso_providers

        else:
            allowed_sso_providers = self.allowed_sso_providers

        api_rate_limit: int | None | Unset
        if isinstance(self.api_rate_limit, Unset):
            api_rate_limit = UNSET
        else:
            api_rate_limit = self.api_rate_limit

        auto_pause_after_failures: int | None | Unset
        if isinstance(self.auto_pause_after_failures, Unset):
            auto_pause_after_failures = UNSET
        else:
            auto_pause_after_failures = self.auto_pause_after_failures

        custom_css: None | str | Unset
        if isinstance(self.custom_css, Unset):
            custom_css = UNSET
        else:
            custom_css = self.custom_css

        date_format: None | str | Unset
        if isinstance(self.date_format, Unset):
            date_format = UNSET
        else:
            date_format = self.date_format

        default_check_interval: int | None | Unset
        if isinstance(self.default_check_interval, Unset):
            default_check_interval = UNSET
        else:
            default_check_interval = self.default_check_interval

        default_grace_period: int | None | Unset
        if isinstance(self.default_grace_period, Unset):
            default_grace_period = UNSET
        else:
            default_grace_period = self.default_grace_period

        default_member_role: None | str | Unset
        if isinstance(self.default_member_role, Unset):
            default_member_role = UNSET
        else:
            default_member_role = self.default_member_role

        default_notification_channels: list[int] | None | Unset
        if isinstance(self.default_notification_channels, Unset):
            default_notification_channels = UNSET
        elif isinstance(self.default_notification_channels, list):
            default_notification_channels = self.default_notification_channels

        else:
            default_notification_channels = self.default_notification_channels

        default_slo_target: float | None | Unset
        if isinstance(self.default_slo_target, Unset):
            default_slo_target = UNSET
        else:
            default_slo_target = self.default_slo_target

        default_slo_window_days: int | None | Unset
        if isinstance(self.default_slo_window_days, Unset):
            default_slo_window_days = UNSET
        else:
            default_slo_window_days = self.default_slo_window_days

        default_timeout: int | None | Unset
        if isinstance(self.default_timeout, Unset):
            default_timeout = UNSET
        else:
            default_timeout = self.default_timeout

        domain_expiry_warning_days: int | None | Unset
        if isinstance(self.domain_expiry_warning_days, Unset):
            domain_expiry_warning_days = UNSET
        else:
            domain_expiry_warning_days = self.domain_expiry_warning_days

        effective_incident_retention_days: int | None | Unset
        if isinstance(self.effective_incident_retention_days, Unset):
            effective_incident_retention_days = UNSET
        else:
            effective_incident_retention_days = self.effective_incident_retention_days

        effective_metrics_retention_days: int | None | Unset
        if isinstance(self.effective_metrics_retention_days, Unset):
            effective_metrics_retention_days = UNSET
        else:
            effective_metrics_retention_days = self.effective_metrics_retention_days

        favicon_url: None | str | Unset
        if isinstance(self.favicon_url, Unset):
            favicon_url = UNSET
        else:
            favicon_url = self.favicon_url

        incident_retention_days: int | None | Unset
        if isinstance(self.incident_retention_days, Unset):
            incident_retention_days = UNSET
        else:
            incident_retention_days = self.incident_retention_days

        invitation_expiry_days: int | None | Unset
        if isinstance(self.invitation_expiry_days, Unset):
            invitation_expiry_days = UNSET
        else:
            invitation_expiry_days = self.invitation_expiry_days

        log_retention_days: int | None | Unset
        if isinstance(self.log_retention_days, Unset):
            log_retention_days = UNSET
        else:
            log_retention_days = self.log_retention_days

        logo_url: None | str | Unset
        if isinstance(self.logo_url, Unset):
            logo_url = UNSET
        else:
            logo_url = self.logo_url

        members_can_create_checks: bool | None | Unset
        if isinstance(self.members_can_create_checks, Unset):
            members_can_create_checks = UNSET
        else:
            members_can_create_checks = self.members_can_create_checks

        members_can_manage_channels: bool | None | Unset
        if isinstance(self.members_can_manage_channels, Unset):
            members_can_manage_channels = UNSET
        else:
            members_can_manage_channels = self.members_can_manage_channels

        metrics_retention_days: int | None | Unset
        if isinstance(self.metrics_retention_days, Unset):
            metrics_retention_days = UNSET
        else:
            metrics_retention_days = self.metrics_retention_days

        primary_color: None | str | Unset
        if isinstance(self.primary_color, Unset):
            primary_color = UNSET
        else:
            primary_color = self.primary_color

        quiet_hours_channels: list[int] | None | Unset
        if isinstance(self.quiet_hours_channels, Unset):
            quiet_hours_channels = UNSET
        elif isinstance(self.quiet_hours_channels, list):
            quiet_hours_channels = self.quiet_hours_channels

        else:
            quiet_hours_channels = self.quiet_hours_channels

        quiet_hours_enabled: bool | None | Unset
        if isinstance(self.quiet_hours_enabled, Unset):
            quiet_hours_enabled = UNSET
        else:
            quiet_hours_enabled = self.quiet_hours_enabled

        quiet_hours_end: None | str | Unset
        if isinstance(self.quiet_hours_end, Unset):
            quiet_hours_end = UNSET
        else:
            quiet_hours_end = self.quiet_hours_end

        quiet_hours_start: None | str | Unset
        if isinstance(self.quiet_hours_start, Unset):
            quiet_hours_start = UNSET
        else:
            quiet_hours_start = self.quiet_hours_start

        require_2fa: bool | None | Unset
        if isinstance(self.require_2fa, Unset):
            require_2fa = UNSET
        else:
            require_2fa = self.require_2fa

        require_sso: bool | None | Unset
        if isinstance(self.require_sso, Unset):
            require_sso = UNSET
        else:
            require_sso = self.require_sso

        session_timeout_minutes: int | None | Unset
        if isinstance(self.session_timeout_minutes, Unset):
            session_timeout_minutes = UNSET
        else:
            session_timeout_minutes = self.session_timeout_minutes

        slo_exclude_maintenance: bool | None | Unset
        if isinstance(self.slo_exclude_maintenance, Unset):
            slo_exclude_maintenance = UNSET
        else:
            slo_exclude_maintenance = self.slo_exclude_maintenance

        ssl_expiry_warning_days: int | None | Unset
        if isinstance(self.ssl_expiry_warning_days, Unset):
            ssl_expiry_warning_days = UNSET
        else:
            ssl_expiry_warning_days = self.ssl_expiry_warning_days

        sso_auto_provision: bool | None | Unset
        if isinstance(self.sso_auto_provision, Unset):
            sso_auto_provision = UNSET
        else:
            sso_auto_provision = self.sso_auto_provision

        sso_default_role: None | str | Unset
        if isinstance(self.sso_default_role, Unset):
            sso_default_role = UNSET
        else:
            sso_default_role = self.sso_default_role

        sso_jit_provisioning: bool | None | Unset
        if isinstance(self.sso_jit_provisioning, Unset):
            sso_jit_provisioning = UNSET
        else:
            sso_jit_provisioning = self.sso_jit_provisioning

        time_format: None | str | Unset
        if isinstance(self.time_format, Unset):
            time_format = UNSET
        else:
            time_format = self.time_format

        timezone: None | str | Unset
        if isinstance(self.timezone, Unset):
            timezone = UNSET
        else:
            timezone = self.timezone

        uptime_exclude_maintenance: bool | None | Unset
        if isinstance(self.uptime_exclude_maintenance, Unset):
            uptime_exclude_maintenance = UNSET
        else:
            uptime_exclude_maintenance = self.uptime_exclude_maintenance

        viewers_can_see_logs: bool | None | Unset
        if isinstance(self.viewers_can_see_logs, Unset):
            viewers_can_see_logs = UNSET
        else:
            viewers_can_see_logs = self.viewers_can_see_logs

        warroom_auto_delay_minutes: int | None | Unset
        if isinstance(self.warroom_auto_delay_minutes, Unset):
            warroom_auto_delay_minutes = UNSET
        else:
            warroom_auto_delay_minutes = self.warroom_auto_delay_minutes

        warroom_auto_enabled: bool | None | Unset
        if isinstance(self.warroom_auto_enabled, Unset):
            warroom_auto_enabled = UNSET
        else:
            warroom_auto_enabled = self.warroom_auto_enabled

        warroom_auto_notify_oncall: bool | None | Unset
        if isinstance(self.warroom_auto_notify_oncall, Unset):
            warroom_auto_notify_oncall = UNSET
        else:
            warroom_auto_notify_oncall = self.warroom_auto_notify_oncall

        warroom_default_call_provider: None | str | Unset
        if isinstance(self.warroom_default_call_provider, Unset):
            warroom_default_call_provider = UNSET
        else:
            warroom_default_call_provider = self.warroom_default_call_provider

        warroom_default_provider: None | str | Unset
        if isinstance(self.warroom_default_provider, Unset):
            warroom_default_provider = UNSET
        else:
            warroom_default_provider = self.warroom_default_provider

        warroom_discord_bot_token_masked: None | str | Unset
        if isinstance(self.warroom_discord_bot_token_masked, Unset):
            warroom_discord_bot_token_masked = UNSET
        else:
            warroom_discord_bot_token_masked = self.warroom_discord_bot_token_masked

        warroom_discord_category_id: None | str | Unset
        if isinstance(self.warroom_discord_category_id, Unset):
            warroom_discord_category_id = UNSET
        else:
            warroom_discord_category_id = self.warroom_discord_category_id

        warroom_discord_guild_id: None | str | Unset
        if isinstance(self.warroom_discord_guild_id, Unset):
            warroom_discord_guild_id = UNSET
        else:
            warroom_discord_guild_id = self.warroom_discord_guild_id

        warroom_google_credentials_masked: None | str | Unset
        if isinstance(self.warroom_google_credentials_masked, Unset):
            warroom_google_credentials_masked = UNSET
        else:
            warroom_google_credentials_masked = self.warroom_google_credentials_masked

        warroom_google_impersonate_email: None | str | Unset
        if isinstance(self.warroom_google_impersonate_email, Unset):
            warroom_google_impersonate_email = UNSET
        else:
            warroom_google_impersonate_email = self.warroom_google_impersonate_email

        warroom_jitsi_base_url: None | str | Unset
        if isinstance(self.warroom_jitsi_base_url, Unset):
            warroom_jitsi_base_url = UNSET
        else:
            warroom_jitsi_base_url = self.warroom_jitsi_base_url

        warroom_msteams_client_id: None | str | Unset
        if isinstance(self.warroom_msteams_client_id, Unset):
            warroom_msteams_client_id = UNSET
        else:
            warroom_msteams_client_id = self.warroom_msteams_client_id

        warroom_msteams_client_secret_masked: None | str | Unset
        if isinstance(self.warroom_msteams_client_secret_masked, Unset):
            warroom_msteams_client_secret_masked = UNSET
        else:
            warroom_msteams_client_secret_masked = (
                self.warroom_msteams_client_secret_masked
            )

        warroom_msteams_organizer_user_id: None | str | Unset
        if isinstance(self.warroom_msteams_organizer_user_id, Unset):
            warroom_msteams_organizer_user_id = UNSET
        else:
            warroom_msteams_organizer_user_id = self.warroom_msteams_organizer_user_id

        warroom_msteams_tenant_id: None | str | Unset
        if isinstance(self.warroom_msteams_tenant_id, Unset):
            warroom_msteams_tenant_id = UNSET
        else:
            warroom_msteams_tenant_id = self.warroom_msteams_tenant_id

        warroom_slack_bot_token_masked: None | str | Unset
        if isinstance(self.warroom_slack_bot_token_masked, Unset):
            warroom_slack_bot_token_masked = UNSET
        else:
            warroom_slack_bot_token_masked = self.warroom_slack_bot_token_masked

        warroom_zoom_account_id: None | str | Unset
        if isinstance(self.warroom_zoom_account_id, Unset):
            warroom_zoom_account_id = UNSET
        else:
            warroom_zoom_account_id = self.warroom_zoom_account_id

        warroom_zoom_client_id: None | str | Unset
        if isinstance(self.warroom_zoom_client_id, Unset):
            warroom_zoom_client_id = UNSET
        else:
            warroom_zoom_client_id = self.warroom_zoom_client_id

        warroom_zoom_client_secret_masked: None | str | Unset
        if isinstance(self.warroom_zoom_client_secret_masked, Unset):
            warroom_zoom_client_secret_masked = UNSET
        else:
            warroom_zoom_client_secret_masked = self.warroom_zoom_client_secret_masked

        webhook_default_headers: dict[str, Any] | None | Unset
        if isinstance(self.webhook_default_headers, Unset):
            webhook_default_headers = UNSET
        elif isinstance(
            self.webhook_default_headers,
            OrganizationSettingsResponseWebhookDefaultHeadersType0,
        ):
            webhook_default_headers = self.webhook_default_headers.to_dict()
        else:
            webhook_default_headers = self.webhook_default_headers

        webhook_retry_count: int | None | Unset
        if isinstance(self.webhook_retry_count, Unset):
            webhook_retry_count = UNSET
        else:
            webhook_retry_count = self.webhook_retry_count

        webhook_timeout_seconds: int | None | Unset
        if isinstance(self.webhook_timeout_seconds, Unset):
            webhook_timeout_seconds = UNSET
        else:
            webhook_timeout_seconds = self.webhook_timeout_seconds

        week_start: None | str | Unset
        if isinstance(self.week_start, Unset):
            week_start = UNSET
        else:
            week_start = self.week_start

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "created_at": created_at,
                "id": id,
                "organization_id": organization_id,
                "updated_at": updated_at,
            }
        )
        if alert_aggregation_minutes is not UNSET:
            field_dict["alert_aggregation_minutes"] = alert_aggregation_minutes
        if alert_delay_seconds is not UNSET:
            field_dict["alert_delay_seconds"] = alert_delay_seconds
        if allowed_ip_ranges is not UNSET:
            field_dict["allowed_ip_ranges"] = allowed_ip_ranges
        if allowed_sso_providers is not UNSET:
            field_dict["allowed_sso_providers"] = allowed_sso_providers
        if api_rate_limit is not UNSET:
            field_dict["api_rate_limit"] = api_rate_limit
        if auto_pause_after_failures is not UNSET:
            field_dict["auto_pause_after_failures"] = auto_pause_after_failures
        if custom_css is not UNSET:
            field_dict["custom_css"] = custom_css
        if date_format is not UNSET:
            field_dict["date_format"] = date_format
        if default_check_interval is not UNSET:
            field_dict["default_check_interval"] = default_check_interval
        if default_grace_period is not UNSET:
            field_dict["default_grace_period"] = default_grace_period
        if default_member_role is not UNSET:
            field_dict["default_member_role"] = default_member_role
        if default_notification_channels is not UNSET:
            field_dict["default_notification_channels"] = default_notification_channels
        if default_slo_target is not UNSET:
            field_dict["default_slo_target"] = default_slo_target
        if default_slo_window_days is not UNSET:
            field_dict["default_slo_window_days"] = default_slo_window_days
        if default_timeout is not UNSET:
            field_dict["default_timeout"] = default_timeout
        if domain_expiry_warning_days is not UNSET:
            field_dict["domain_expiry_warning_days"] = domain_expiry_warning_days
        if effective_incident_retention_days is not UNSET:
            field_dict["effective_incident_retention_days"] = (
                effective_incident_retention_days
            )
        if effective_metrics_retention_days is not UNSET:
            field_dict["effective_metrics_retention_days"] = (
                effective_metrics_retention_days
            )
        if favicon_url is not UNSET:
            field_dict["favicon_url"] = favicon_url
        if incident_retention_days is not UNSET:
            field_dict["incident_retention_days"] = incident_retention_days
        if invitation_expiry_days is not UNSET:
            field_dict["invitation_expiry_days"] = invitation_expiry_days
        if log_retention_days is not UNSET:
            field_dict["log_retention_days"] = log_retention_days
        if logo_url is not UNSET:
            field_dict["logo_url"] = logo_url
        if members_can_create_checks is not UNSET:
            field_dict["members_can_create_checks"] = members_can_create_checks
        if members_can_manage_channels is not UNSET:
            field_dict["members_can_manage_channels"] = members_can_manage_channels
        if metrics_retention_days is not UNSET:
            field_dict["metrics_retention_days"] = metrics_retention_days
        if primary_color is not UNSET:
            field_dict["primary_color"] = primary_color
        if quiet_hours_channels is not UNSET:
            field_dict["quiet_hours_channels"] = quiet_hours_channels
        if quiet_hours_enabled is not UNSET:
            field_dict["quiet_hours_enabled"] = quiet_hours_enabled
        if quiet_hours_end is not UNSET:
            field_dict["quiet_hours_end"] = quiet_hours_end
        if quiet_hours_start is not UNSET:
            field_dict["quiet_hours_start"] = quiet_hours_start
        if require_2fa is not UNSET:
            field_dict["require_2fa"] = require_2fa
        if require_sso is not UNSET:
            field_dict["require_sso"] = require_sso
        if session_timeout_minutes is not UNSET:
            field_dict["session_timeout_minutes"] = session_timeout_minutes
        if slo_exclude_maintenance is not UNSET:
            field_dict["slo_exclude_maintenance"] = slo_exclude_maintenance
        if ssl_expiry_warning_days is not UNSET:
            field_dict["ssl_expiry_warning_days"] = ssl_expiry_warning_days
        if sso_auto_provision is not UNSET:
            field_dict["sso_auto_provision"] = sso_auto_provision
        if sso_default_role is not UNSET:
            field_dict["sso_default_role"] = sso_default_role
        if sso_jit_provisioning is not UNSET:
            field_dict["sso_jit_provisioning"] = sso_jit_provisioning
        if time_format is not UNSET:
            field_dict["time_format"] = time_format
        if timezone is not UNSET:
            field_dict["timezone"] = timezone
        if uptime_exclude_maintenance is not UNSET:
            field_dict["uptime_exclude_maintenance"] = uptime_exclude_maintenance
        if viewers_can_see_logs is not UNSET:
            field_dict["viewers_can_see_logs"] = viewers_can_see_logs
        if warroom_auto_delay_minutes is not UNSET:
            field_dict["warroom_auto_delay_minutes"] = warroom_auto_delay_minutes
        if warroom_auto_enabled is not UNSET:
            field_dict["warroom_auto_enabled"] = warroom_auto_enabled
        if warroom_auto_notify_oncall is not UNSET:
            field_dict["warroom_auto_notify_oncall"] = warroom_auto_notify_oncall
        if warroom_default_call_provider is not UNSET:
            field_dict["warroom_default_call_provider"] = warroom_default_call_provider
        if warroom_default_provider is not UNSET:
            field_dict["warroom_default_provider"] = warroom_default_provider
        if warroom_discord_bot_token_masked is not UNSET:
            field_dict["warroom_discord_bot_token_masked"] = (
                warroom_discord_bot_token_masked
            )
        if warroom_discord_category_id is not UNSET:
            field_dict["warroom_discord_category_id"] = warroom_discord_category_id
        if warroom_discord_guild_id is not UNSET:
            field_dict["warroom_discord_guild_id"] = warroom_discord_guild_id
        if warroom_google_credentials_masked is not UNSET:
            field_dict["warroom_google_credentials_masked"] = (
                warroom_google_credentials_masked
            )
        if warroom_google_impersonate_email is not UNSET:
            field_dict["warroom_google_impersonate_email"] = (
                warroom_google_impersonate_email
            )
        if warroom_jitsi_base_url is not UNSET:
            field_dict["warroom_jitsi_base_url"] = warroom_jitsi_base_url
        if warroom_msteams_client_id is not UNSET:
            field_dict["warroom_msteams_client_id"] = warroom_msteams_client_id
        if warroom_msteams_client_secret_masked is not UNSET:
            field_dict["warroom_msteams_client_secret_masked"] = (
                warroom_msteams_client_secret_masked
            )
        if warroom_msteams_organizer_user_id is not UNSET:
            field_dict["warroom_msteams_organizer_user_id"] = (
                warroom_msteams_organizer_user_id
            )
        if warroom_msteams_tenant_id is not UNSET:
            field_dict["warroom_msteams_tenant_id"] = warroom_msteams_tenant_id
        if warroom_slack_bot_token_masked is not UNSET:
            field_dict["warroom_slack_bot_token_masked"] = (
                warroom_slack_bot_token_masked
            )
        if warroom_zoom_account_id is not UNSET:
            field_dict["warroom_zoom_account_id"] = warroom_zoom_account_id
        if warroom_zoom_client_id is not UNSET:
            field_dict["warroom_zoom_client_id"] = warroom_zoom_client_id
        if warroom_zoom_client_secret_masked is not UNSET:
            field_dict["warroom_zoom_client_secret_masked"] = (
                warroom_zoom_client_secret_masked
            )
        if webhook_default_headers is not UNSET:
            field_dict["webhook_default_headers"] = webhook_default_headers
        if webhook_retry_count is not UNSET:
            field_dict["webhook_retry_count"] = webhook_retry_count
        if webhook_timeout_seconds is not UNSET:
            field_dict["webhook_timeout_seconds"] = webhook_timeout_seconds
        if week_start is not UNSET:
            field_dict["week_start"] = week_start

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.organization_settings_response_webhook_default_headers_type_0 import (
            OrganizationSettingsResponseWebhookDefaultHeadersType0,
        )

        d = dict(src_dict)
        created_at = d.pop("created_at")

        id = d.pop("id")

        organization_id = d.pop("organization_id")

        updated_at = d.pop("updated_at")

        def _parse_alert_aggregation_minutes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        alert_aggregation_minutes = _parse_alert_aggregation_minutes(
            d.pop("alert_aggregation_minutes", UNSET)
        )

        def _parse_alert_delay_seconds(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        alert_delay_seconds = _parse_alert_delay_seconds(
            d.pop("alert_delay_seconds", UNSET)
        )

        def _parse_allowed_ip_ranges(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                allowed_ip_ranges_type_0 = cast(list[str], data)

                return allowed_ip_ranges_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        allowed_ip_ranges = _parse_allowed_ip_ranges(d.pop("allowed_ip_ranges", UNSET))

        def _parse_allowed_sso_providers(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                allowed_sso_providers_type_0 = cast(list[str], data)

                return allowed_sso_providers_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        allowed_sso_providers = _parse_allowed_sso_providers(
            d.pop("allowed_sso_providers", UNSET)
        )

        def _parse_api_rate_limit(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        api_rate_limit = _parse_api_rate_limit(d.pop("api_rate_limit", UNSET))

        def _parse_auto_pause_after_failures(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        auto_pause_after_failures = _parse_auto_pause_after_failures(
            d.pop("auto_pause_after_failures", UNSET)
        )

        def _parse_custom_css(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        custom_css = _parse_custom_css(d.pop("custom_css", UNSET))

        def _parse_date_format(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        date_format = _parse_date_format(d.pop("date_format", UNSET))

        def _parse_default_check_interval(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        default_check_interval = _parse_default_check_interval(
            d.pop("default_check_interval", UNSET)
        )

        def _parse_default_grace_period(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        default_grace_period = _parse_default_grace_period(
            d.pop("default_grace_period", UNSET)
        )

        def _parse_default_member_role(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        default_member_role = _parse_default_member_role(
            d.pop("default_member_role", UNSET)
        )

        def _parse_default_notification_channels(
            data: object,
        ) -> list[int] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                default_notification_channels_type_0 = cast(list[int], data)

                return default_notification_channels_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int] | None | Unset, data)

        default_notification_channels = _parse_default_notification_channels(
            d.pop("default_notification_channels", UNSET)
        )

        def _parse_default_slo_target(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        default_slo_target = _parse_default_slo_target(
            d.pop("default_slo_target", UNSET)
        )

        def _parse_default_slo_window_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        default_slo_window_days = _parse_default_slo_window_days(
            d.pop("default_slo_window_days", UNSET)
        )

        def _parse_default_timeout(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        default_timeout = _parse_default_timeout(d.pop("default_timeout", UNSET))

        def _parse_domain_expiry_warning_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        domain_expiry_warning_days = _parse_domain_expiry_warning_days(
            d.pop("domain_expiry_warning_days", UNSET)
        )

        def _parse_effective_incident_retention_days(
            data: object,
        ) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        effective_incident_retention_days = _parse_effective_incident_retention_days(
            d.pop("effective_incident_retention_days", UNSET)
        )

        def _parse_effective_metrics_retention_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        effective_metrics_retention_days = _parse_effective_metrics_retention_days(
            d.pop("effective_metrics_retention_days", UNSET)
        )

        def _parse_favicon_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        favicon_url = _parse_favicon_url(d.pop("favicon_url", UNSET))

        def _parse_incident_retention_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        incident_retention_days = _parse_incident_retention_days(
            d.pop("incident_retention_days", UNSET)
        )

        def _parse_invitation_expiry_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        invitation_expiry_days = _parse_invitation_expiry_days(
            d.pop("invitation_expiry_days", UNSET)
        )

        def _parse_log_retention_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        log_retention_days = _parse_log_retention_days(
            d.pop("log_retention_days", UNSET)
        )

        def _parse_logo_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        logo_url = _parse_logo_url(d.pop("logo_url", UNSET))

        def _parse_members_can_create_checks(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        members_can_create_checks = _parse_members_can_create_checks(
            d.pop("members_can_create_checks", UNSET)
        )

        def _parse_members_can_manage_channels(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        members_can_manage_channels = _parse_members_can_manage_channels(
            d.pop("members_can_manage_channels", UNSET)
        )

        def _parse_metrics_retention_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        metrics_retention_days = _parse_metrics_retention_days(
            d.pop("metrics_retention_days", UNSET)
        )

        def _parse_primary_color(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        primary_color = _parse_primary_color(d.pop("primary_color", UNSET))

        def _parse_quiet_hours_channels(data: object) -> list[int] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                quiet_hours_channels_type_0 = cast(list[int], data)

                return quiet_hours_channels_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int] | None | Unset, data)

        quiet_hours_channels = _parse_quiet_hours_channels(
            d.pop("quiet_hours_channels", UNSET)
        )

        def _parse_quiet_hours_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        quiet_hours_enabled = _parse_quiet_hours_enabled(
            d.pop("quiet_hours_enabled", UNSET)
        )

        def _parse_quiet_hours_end(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        quiet_hours_end = _parse_quiet_hours_end(d.pop("quiet_hours_end", UNSET))

        def _parse_quiet_hours_start(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        quiet_hours_start = _parse_quiet_hours_start(d.pop("quiet_hours_start", UNSET))

        def _parse_require_2fa(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        require_2fa = _parse_require_2fa(d.pop("require_2fa", UNSET))

        def _parse_require_sso(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        require_sso = _parse_require_sso(d.pop("require_sso", UNSET))

        def _parse_session_timeout_minutes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        session_timeout_minutes = _parse_session_timeout_minutes(
            d.pop("session_timeout_minutes", UNSET)
        )

        def _parse_slo_exclude_maintenance(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        slo_exclude_maintenance = _parse_slo_exclude_maintenance(
            d.pop("slo_exclude_maintenance", UNSET)
        )

        def _parse_ssl_expiry_warning_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        ssl_expiry_warning_days = _parse_ssl_expiry_warning_days(
            d.pop("ssl_expiry_warning_days", UNSET)
        )

        def _parse_sso_auto_provision(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        sso_auto_provision = _parse_sso_auto_provision(
            d.pop("sso_auto_provision", UNSET)
        )

        def _parse_sso_default_role(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sso_default_role = _parse_sso_default_role(d.pop("sso_default_role", UNSET))

        def _parse_sso_jit_provisioning(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        sso_jit_provisioning = _parse_sso_jit_provisioning(
            d.pop("sso_jit_provisioning", UNSET)
        )

        def _parse_time_format(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        time_format = _parse_time_format(d.pop("time_format", UNSET))

        def _parse_timezone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        timezone = _parse_timezone(d.pop("timezone", UNSET))

        def _parse_uptime_exclude_maintenance(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        uptime_exclude_maintenance = _parse_uptime_exclude_maintenance(
            d.pop("uptime_exclude_maintenance", UNSET)
        )

        def _parse_viewers_can_see_logs(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        viewers_can_see_logs = _parse_viewers_can_see_logs(
            d.pop("viewers_can_see_logs", UNSET)
        )

        def _parse_warroom_auto_delay_minutes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        warroom_auto_delay_minutes = _parse_warroom_auto_delay_minutes(
            d.pop("warroom_auto_delay_minutes", UNSET)
        )

        def _parse_warroom_auto_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        warroom_auto_enabled = _parse_warroom_auto_enabled(
            d.pop("warroom_auto_enabled", UNSET)
        )

        def _parse_warroom_auto_notify_oncall(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        warroom_auto_notify_oncall = _parse_warroom_auto_notify_oncall(
            d.pop("warroom_auto_notify_oncall", UNSET)
        )

        def _parse_warroom_default_call_provider(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        warroom_default_call_provider = _parse_warroom_default_call_provider(
            d.pop("warroom_default_call_provider", UNSET)
        )

        def _parse_warroom_default_provider(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        warroom_default_provider = _parse_warroom_default_provider(
            d.pop("warroom_default_provider", UNSET)
        )

        def _parse_warroom_discord_bot_token_masked(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        warroom_discord_bot_token_masked = _parse_warroom_discord_bot_token_masked(
            d.pop("warroom_discord_bot_token_masked", UNSET)
        )

        def _parse_warroom_discord_category_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        warroom_discord_category_id = _parse_warroom_discord_category_id(
            d.pop("warroom_discord_category_id", UNSET)
        )

        def _parse_warroom_discord_guild_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        warroom_discord_guild_id = _parse_warroom_discord_guild_id(
            d.pop("warroom_discord_guild_id", UNSET)
        )

        def _parse_warroom_google_credentials_masked(
            data: object,
        ) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        warroom_google_credentials_masked = _parse_warroom_google_credentials_masked(
            d.pop("warroom_google_credentials_masked", UNSET)
        )

        def _parse_warroom_google_impersonate_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        warroom_google_impersonate_email = _parse_warroom_google_impersonate_email(
            d.pop("warroom_google_impersonate_email", UNSET)
        )

        def _parse_warroom_jitsi_base_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        warroom_jitsi_base_url = _parse_warroom_jitsi_base_url(
            d.pop("warroom_jitsi_base_url", UNSET)
        )

        def _parse_warroom_msteams_client_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        warroom_msteams_client_id = _parse_warroom_msteams_client_id(
            d.pop("warroom_msteams_client_id", UNSET)
        )

        def _parse_warroom_msteams_client_secret_masked(
            data: object,
        ) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        warroom_msteams_client_secret_masked = (
            _parse_warroom_msteams_client_secret_masked(
                d.pop("warroom_msteams_client_secret_masked", UNSET)
            )
        )

        def _parse_warroom_msteams_organizer_user_id(
            data: object,
        ) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        warroom_msteams_organizer_user_id = _parse_warroom_msteams_organizer_user_id(
            d.pop("warroom_msteams_organizer_user_id", UNSET)
        )

        def _parse_warroom_msteams_tenant_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        warroom_msteams_tenant_id = _parse_warroom_msteams_tenant_id(
            d.pop("warroom_msteams_tenant_id", UNSET)
        )

        def _parse_warroom_slack_bot_token_masked(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        warroom_slack_bot_token_masked = _parse_warroom_slack_bot_token_masked(
            d.pop("warroom_slack_bot_token_masked", UNSET)
        )

        def _parse_warroom_zoom_account_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        warroom_zoom_account_id = _parse_warroom_zoom_account_id(
            d.pop("warroom_zoom_account_id", UNSET)
        )

        def _parse_warroom_zoom_client_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        warroom_zoom_client_id = _parse_warroom_zoom_client_id(
            d.pop("warroom_zoom_client_id", UNSET)
        )

        def _parse_warroom_zoom_client_secret_masked(
            data: object,
        ) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        warroom_zoom_client_secret_masked = _parse_warroom_zoom_client_secret_masked(
            d.pop("warroom_zoom_client_secret_masked", UNSET)
        )

        def _parse_webhook_default_headers(
            data: object,
        ) -> None | OrganizationSettingsResponseWebhookDefaultHeadersType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                webhook_default_headers_type_0 = (
                    OrganizationSettingsResponseWebhookDefaultHeadersType0.from_dict(
                        data
                    )
                )

                return webhook_default_headers_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None | OrganizationSettingsResponseWebhookDefaultHeadersType0 | Unset,
                data,
            )

        webhook_default_headers = _parse_webhook_default_headers(
            d.pop("webhook_default_headers", UNSET)
        )

        def _parse_webhook_retry_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        webhook_retry_count = _parse_webhook_retry_count(
            d.pop("webhook_retry_count", UNSET)
        )

        def _parse_webhook_timeout_seconds(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        webhook_timeout_seconds = _parse_webhook_timeout_seconds(
            d.pop("webhook_timeout_seconds", UNSET)
        )

        def _parse_week_start(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        week_start = _parse_week_start(d.pop("week_start", UNSET))

        organization_settings_response = cls(
            created_at=created_at,
            id=id,
            organization_id=organization_id,
            updated_at=updated_at,
            alert_aggregation_minutes=alert_aggregation_minutes,
            alert_delay_seconds=alert_delay_seconds,
            allowed_ip_ranges=allowed_ip_ranges,
            allowed_sso_providers=allowed_sso_providers,
            api_rate_limit=api_rate_limit,
            auto_pause_after_failures=auto_pause_after_failures,
            custom_css=custom_css,
            date_format=date_format,
            default_check_interval=default_check_interval,
            default_grace_period=default_grace_period,
            default_member_role=default_member_role,
            default_notification_channels=default_notification_channels,
            default_slo_target=default_slo_target,
            default_slo_window_days=default_slo_window_days,
            default_timeout=default_timeout,
            domain_expiry_warning_days=domain_expiry_warning_days,
            effective_incident_retention_days=effective_incident_retention_days,
            effective_metrics_retention_days=effective_metrics_retention_days,
            favicon_url=favicon_url,
            incident_retention_days=incident_retention_days,
            invitation_expiry_days=invitation_expiry_days,
            log_retention_days=log_retention_days,
            logo_url=logo_url,
            members_can_create_checks=members_can_create_checks,
            members_can_manage_channels=members_can_manage_channels,
            metrics_retention_days=metrics_retention_days,
            primary_color=primary_color,
            quiet_hours_channels=quiet_hours_channels,
            quiet_hours_enabled=quiet_hours_enabled,
            quiet_hours_end=quiet_hours_end,
            quiet_hours_start=quiet_hours_start,
            require_2fa=require_2fa,
            require_sso=require_sso,
            session_timeout_minutes=session_timeout_minutes,
            slo_exclude_maintenance=slo_exclude_maintenance,
            ssl_expiry_warning_days=ssl_expiry_warning_days,
            sso_auto_provision=sso_auto_provision,
            sso_default_role=sso_default_role,
            sso_jit_provisioning=sso_jit_provisioning,
            time_format=time_format,
            timezone=timezone,
            uptime_exclude_maintenance=uptime_exclude_maintenance,
            viewers_can_see_logs=viewers_can_see_logs,
            warroom_auto_delay_minutes=warroom_auto_delay_minutes,
            warroom_auto_enabled=warroom_auto_enabled,
            warroom_auto_notify_oncall=warroom_auto_notify_oncall,
            warroom_default_call_provider=warroom_default_call_provider,
            warroom_default_provider=warroom_default_provider,
            warroom_discord_bot_token_masked=warroom_discord_bot_token_masked,
            warroom_discord_category_id=warroom_discord_category_id,
            warroom_discord_guild_id=warroom_discord_guild_id,
            warroom_google_credentials_masked=warroom_google_credentials_masked,
            warroom_google_impersonate_email=warroom_google_impersonate_email,
            warroom_jitsi_base_url=warroom_jitsi_base_url,
            warroom_msteams_client_id=warroom_msteams_client_id,
            warroom_msteams_client_secret_masked=warroom_msteams_client_secret_masked,
            warroom_msteams_organizer_user_id=warroom_msteams_organizer_user_id,
            warroom_msteams_tenant_id=warroom_msteams_tenant_id,
            warroom_slack_bot_token_masked=warroom_slack_bot_token_masked,
            warroom_zoom_account_id=warroom_zoom_account_id,
            warroom_zoom_client_id=warroom_zoom_client_id,
            warroom_zoom_client_secret_masked=warroom_zoom_client_secret_masked,
            webhook_default_headers=webhook_default_headers,
            webhook_retry_count=webhook_retry_count,
            webhook_timeout_seconds=webhook_timeout_seconds,
            week_start=week_start,
        )

        organization_settings_response.additional_properties = d
        return organization_settings_response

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
