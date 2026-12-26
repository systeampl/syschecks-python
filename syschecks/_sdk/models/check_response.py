from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.auth_method import AuthMethod
from ..models.check_status import CheckStatus
from ..models.schedule_type import ScheduleType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.agent_source_state import AgentSourceState
    from ..models.bot_ua_state_response import BotUaStateResponse
    from ..models.check_response_agent_location_statuses_type_0 import (
        CheckResponseAgentLocationStatusesType0,
    )
    from ..models.check_response_agent_names_type_0 import CheckResponseAgentNamesType0
    from ..models.check_response_api_scenario_secrets_type_0 import (
        CheckResponseApiScenarioSecretsType0,
    )
    from ..models.check_response_api_scenario_steps_type_0 import (
        CheckResponseApiScenarioStepsType0,
    )
    from ..models.check_response_check_source_critical_type_0 import (
        CheckResponseCheckSourceCriticalType0,
    )
    from ..models.check_response_dns_approved_snapshot_type_0 import (
        CheckResponseDnsApprovedSnapshotType0,
    )
    from ..models.check_response_dns_records_config_type_0 import (
        CheckResponseDnsRecordsConfigType0,
    )
    from ..models.check_response_dns_records_results_type_0 import (
        CheckResponseDnsRecordsResultsType0,
    )
    from ..models.check_response_http_headers_type_0 import (
        CheckResponseHttpHeadersType0,
    )
    from ..models.check_response_mail_results_type_0 import (
        CheckResponseMailResultsType0,
    )
    from ..models.check_response_oidc_config_type_0 import CheckResponseOidcConfigType0
    from ..models.check_response_oidc_realm_statuses_type_0 import (
        CheckResponseOidcRealmStatusesType0,
    )
    from ..models.check_response_pagespeed_results_type_0 import (
        CheckResponsePagespeedResultsType0,
    )


T = TypeVar("T", bound="CheckResponse")


@_attrs_define
class CheckResponse:
    """
    Attributes:
        created_at (str):
        id (int):
        name (str):
        status (CheckStatus):
        updated_at (str):
        uuid (str):
        agent_location_statuses (CheckResponseAgentLocationStatusesType0 | None | Unset):
        agent_names (CheckResponseAgentNamesType0 | None | Unset):
        agent_sources (list[AgentSourceState] | None | Unset):
        alert_after_failures (int | None | Unset):  Default: 1.
        api_scenario_secret_keys (list[str] | None | Unset):
        api_scenario_secrets (CheckResponseApiScenarioSecretsType0 | None | Unset):
        api_scenario_steps (CheckResponseApiScenarioStepsType0 | None | Unset):
        assigned_agent_id (int | None | Unset):
        assigned_agent_ids (list[int] | None | Unset):
        assigned_agent_mode (None | str | Unset):
        assigned_agent_name (None | str | Unset):
        auth_bearer_token (None | str | Unset):
        auth_method (AuthMethod | Unset):
        auth_password (None | str | Unset):
        auth_username (None | str | Unset):
        badge_id (None | str | Unset):
        bot_ua_comparison_enabled (bool | None | Unset):
        bot_ua_interval (int | None | Unset):
        bot_ua_state (BotUaStateResponse | None | Unset):
        check_source_critical (CheckResponseCheckSourceCriticalType0 | None | Unset):
        content_baseline_empty (bool | None | Unset):
        content_change_enabled (bool | None | Unset):  Default: False.
        content_change_severity (None | str | Unset):  Default: 'notify'.
        content_ignore_patterns (list[str] | None | Unset):
        content_match_attribute (None | str | Unset):
        content_match_case_sensitive (bool | None | Unset):  Default: False.
        content_match_enabled (bool | None | Unset):  Default: False.
        content_match_extract (None | str | Unset):
        content_match_selector (None | str | Unset):
        content_match_text (None | str | Unset):
        content_match_type (None | str | Unset):  Default: 'contains'.
        content_unstable (bool | None | Unset):
        cron_expression (None | str | Unset):
        cron_timezone (None | str | Unset):  Default: 'UTC'.
        current_run_id (None | str | Unset):
        db_expected_result (None | str | Unset):
        db_host (None | str | Unset):
        db_name (None | str | Unset):
        db_password (None | str | Unset):
        db_port (int | None | Unset):
        db_query (None | str | Unset):
        db_ssl_enabled (bool | None | Unset):  Default: False.
        db_type (None | str | Unset):
        db_username (None | str | Unset):
        description (None | str | Unset):
        dns_approved_snapshot (CheckResponseDnsApprovedSnapshotType0 | None | Unset):
        dns_change_alert_channel_ids (None | str | Unset):
        dns_change_detection_enabled (bool | None | Unset):  Default: False.
        dns_dkim_record (None | str | Unset):
        dns_dkim_selector (None | str | Unset):
        dns_dkim_valid (bool | None | Unset):
        dns_dmarc_policy (None | str | Unset):
        dns_dmarc_record (None | str | Unset):
        dns_dnssec_enabled (bool | None | Unset):  Default: False.
        dns_expected_ips (list[str] | None | Unset):
        dns_expected_value (None | str | Unset):
        dns_hijack_alert_channel_ids (None | str | Unset):
        dns_hijack_alert_enabled (bool | None | Unset):  Default: False.
        dns_multi_record_enabled (bool | None | Unset):  Default: False.
        dns_record_type (None | str | Unset):  Default: 'A'.
        dns_records_config (CheckResponseDnsRecordsConfigType0 | None | Unset):
        dns_records_results (CheckResponseDnsRecordsResultsType0 | None | Unset):
        dns_server (None | str | Unset):
        dns_soa_alert_on_change (bool | None | Unset):  Default: False.
        dns_soa_expire (int | None | Unset):
        dns_soa_primary_ns (None | str | Unset):
        dns_soa_refresh (int | None | Unset):
        dns_soa_retry (int | None | Unset):
        dns_soa_serial (int | None | Unset):
        dns_spf_record (None | str | Unset):
        dns_spf_valid (bool | None | Unset):
        dns_txt_monitoring_enabled (bool | None | Unset):  Default: False.
        domain_alert_channel_ids (None | str | Unset):
        domain_alert_days (None | str | Unset):  Default: '30,14,7'.
        domain_alert_enabled (bool | None | Unset):  Default: False.
        domain_expiry (None | str | Unset):
        domain_registrar (None | str | Unset):
        effective_interval (int | None | Unset):
        escalation_policy_id (int | None | Unset):
        escalation_policy_name (None | str | Unset):
        expected_status_codes (list[int] | Unset):
        flap_detection_enabled (bool | None | Unset):  Default: False.
        flap_threshold (int | None | Unset):  Default: 5.
        flap_window_minutes (int | None | Unset):  Default: 10.
        ftp_passive (bool | None | Unset):  Default: True.
        ftp_password (None | str | Unset):
        ftp_path (None | str | Unset):
        ftp_protocol (None | str | Unset):  Default: 'FTP'.
        ftp_username (None | str | Unset):
        geo_content_consistency_enabled (bool | None | Unset):  Default: False.
        geo_excluded_locations (list[int] | None | Unset):
        geo_monitoring_enabled (bool | None | Unset):
        grace_period (int | Unset):  Default: 3600.
        host (None | str | Unset):
        http_body (None | str | Unset):
        http_body_type (None | str | Unset):  Default: 'none'.
        http_follow_redirects (bool | None | Unset):  Default: True.
        http_form_check_after_login_url (None | str | Unset):
        http_form_login_enabled (bool | None | Unset):  Default: False.
        http_form_login_success_text (None | str | Unset):
        http_form_login_url (None | str | Unset):
        http_headers (CheckResponseHttpHeadersType0 | None | Unset): Header names; every value is '********'.
        http_method (None | str | Unset):  Default: 'GET'.
        interval (int | Unset):  Default: 86400.
        interval_clamped (bool | Unset):  Default: False.
        is_active (bool | Unset):  Default: True.
        last_duration (int | None | Unset):
        last_ping (None | str | Unset):
        last_ping_ip (None | str | Unset):
        last_ping_user_agent (None | str | Unset):
        last_start (None | str | Unset):
        mail_blacklist_servers (None | str | Unset):
        mail_check_blacklist (bool | None | Unset):
        mail_check_dkim (bool | None | Unset):
        mail_check_dmarc (bool | None | Unset):
        mail_check_ptr (bool | None | Unset):
        mail_check_spf (bool | None | Unset):
        mail_dkim_selectors (None | str | Unset):
        mail_domain (None | str | Unset):
        mail_grade (None | str | Unset):
        mail_imap_enabled (bool | None | Unset):
        mail_imap_port (int | None | Unset):
        mail_imap_ssl (bool | None | Unset):
        mail_pop3_enabled (bool | None | Unset):
        mail_pop3_port (int | None | Unset):
        mail_pop3_ssl (bool | None | Unset):
        mail_results (CheckResponseMailResultsType0 | None | Unset):
        mail_score (int | None | Unset):
        mail_smtp_enabled (bool | None | Unset):
        mail_smtp_open_relay (bool | None | Unset):
        mail_smtp_port (int | None | Unset):
        mail_smtp_starttls (bool | None | Unset):
        no_fresh_data (bool | Unset):  Default: False.
        oidc_config (CheckResponseOidcConfigType0 | None | Unset):
        oidc_realm_statuses (CheckResponseOidcRealmStatusesType0 | None | Unset):
        organization_id (int | None | Unset):
        organization_name (None | str | Unset):
        owner_email (None | str | Unset):
        pagespeed_budget_load_ms (int | None | Unset):
        pagespeed_budget_score (int | None | Unset):
        pagespeed_budget_size_kb (int | None | Unset):
        pagespeed_enabled (bool | None | Unset):
        pagespeed_excluded_locations (list[int] | None | Unset):
        pagespeed_grade (None | str | Unset):
        pagespeed_interval (int | None | Unset):
        pagespeed_results (CheckResponsePagespeedResultsType0 | None | Unset):
        pagespeed_score (int | None | Unset):
        paused_at (None | str | Unset):
        paused_reason (None | str | Unset):
        ping_count (int | None | Unset):  Default: 3.
        port (int | None | Unset):
        project_id (int | None | Unset):
        project_name (None | str | Unset):
        response_assertions (list[Any] | None | Unset):
        response_time (int | None | Unset):
        runbook_url (None | str | Unset):
        schedule_type (ScheduleType | Unset):
        security_headers_grade (None | str | Unset):
        security_headers_score (int | None | Unset):
        service_id (int | None | Unset):
        ssl_alert_channel_ids (None | str | Unset):
        ssl_alert_days (None | str | Unset):  Default: '30,14,3'.
        ssl_alert_enabled (bool | None | Unset):  Default: False.
        ssl_caa_has_record (bool | None | Unset):
        ssl_caa_records (None | str | Unset):
        ssl_caa_status (None | str | Unset):
        ssl_caa_valid (bool | None | Unset):
        ssl_chain_error (None | str | Unset):
        ssl_chain_valid (bool | None | Unset):
        ssl_chain_warning (None | str | Unset):
        ssl_cipher_strength (int | None | Unset):
        ssl_cipher_suite (None | str | Unset):
        ssl_expiry (None | str | Unset):
        ssl_hsts_enabled (bool | None | Unset):
        ssl_hsts_max_age (int | None | Unset):
        ssl_issuer (None | str | Unset):
        ssl_tls_version (None | str | Unset):
        ssl_verify (bool | None | Unset):  Default: True.
        timeout (int | None | Unset):  Default: 5.
        traceroute_on_timeout (bool | None | Unset):  Default: True.
        type_ (str | Unset):  Default: 'heartbeat'.
        url (None | str | Unset):
        user_id (int | None | Unset):
    """

    created_at: str
    id: int
    name: str
    status: CheckStatus
    updated_at: str
    uuid: str
    agent_location_statuses: CheckResponseAgentLocationStatusesType0 | None | Unset = (
        UNSET
    )
    agent_names: CheckResponseAgentNamesType0 | None | Unset = UNSET
    agent_sources: list[AgentSourceState] | None | Unset = UNSET
    alert_after_failures: int | None | Unset = 1
    api_scenario_secret_keys: list[str] | None | Unset = UNSET
    api_scenario_secrets: CheckResponseApiScenarioSecretsType0 | None | Unset = UNSET
    api_scenario_steps: CheckResponseApiScenarioStepsType0 | None | Unset = UNSET
    assigned_agent_id: int | None | Unset = UNSET
    assigned_agent_ids: list[int] | None | Unset = UNSET
    assigned_agent_mode: None | str | Unset = UNSET
    assigned_agent_name: None | str | Unset = UNSET
    auth_bearer_token: None | str | Unset = UNSET
    auth_method: AuthMethod | Unset = UNSET
    auth_password: None | str | Unset = UNSET
    auth_username: None | str | Unset = UNSET
    badge_id: None | str | Unset = UNSET
    bot_ua_comparison_enabled: bool | None | Unset = UNSET
    bot_ua_interval: int | None | Unset = UNSET
    bot_ua_state: BotUaStateResponse | None | Unset = UNSET
    check_source_critical: CheckResponseCheckSourceCriticalType0 | None | Unset = UNSET
    content_baseline_empty: bool | None | Unset = UNSET
    content_change_enabled: bool | None | Unset = False
    content_change_severity: None | str | Unset = "notify"
    content_ignore_patterns: list[str] | None | Unset = UNSET
    content_match_attribute: None | str | Unset = UNSET
    content_match_case_sensitive: bool | None | Unset = False
    content_match_enabled: bool | None | Unset = False
    content_match_extract: None | str | Unset = UNSET
    content_match_selector: None | str | Unset = UNSET
    content_match_text: None | str | Unset = UNSET
    content_match_type: None | str | Unset = "contains"
    content_unstable: bool | None | Unset = UNSET
    cron_expression: None | str | Unset = UNSET
    cron_timezone: None | str | Unset = "UTC"
    current_run_id: None | str | Unset = UNSET
    db_expected_result: None | str | Unset = UNSET
    db_host: None | str | Unset = UNSET
    db_name: None | str | Unset = UNSET
    db_password: None | str | Unset = UNSET
    db_port: int | None | Unset = UNSET
    db_query: None | str | Unset = UNSET
    db_ssl_enabled: bool | None | Unset = False
    db_type: None | str | Unset = UNSET
    db_username: None | str | Unset = UNSET
    description: None | str | Unset = UNSET
    dns_approved_snapshot: CheckResponseDnsApprovedSnapshotType0 | None | Unset = UNSET
    dns_change_alert_channel_ids: None | str | Unset = UNSET
    dns_change_detection_enabled: bool | None | Unset = False
    dns_dkim_record: None | str | Unset = UNSET
    dns_dkim_selector: None | str | Unset = UNSET
    dns_dkim_valid: bool | None | Unset = UNSET
    dns_dmarc_policy: None | str | Unset = UNSET
    dns_dmarc_record: None | str | Unset = UNSET
    dns_dnssec_enabled: bool | None | Unset = False
    dns_expected_ips: list[str] | None | Unset = UNSET
    dns_expected_value: None | str | Unset = UNSET
    dns_hijack_alert_channel_ids: None | str | Unset = UNSET
    dns_hijack_alert_enabled: bool | None | Unset = False
    dns_multi_record_enabled: bool | None | Unset = False
    dns_record_type: None | str | Unset = "A"
    dns_records_config: CheckResponseDnsRecordsConfigType0 | None | Unset = UNSET
    dns_records_results: CheckResponseDnsRecordsResultsType0 | None | Unset = UNSET
    dns_server: None | str | Unset = UNSET
    dns_soa_alert_on_change: bool | None | Unset = False
    dns_soa_expire: int | None | Unset = UNSET
    dns_soa_primary_ns: None | str | Unset = UNSET
    dns_soa_refresh: int | None | Unset = UNSET
    dns_soa_retry: int | None | Unset = UNSET
    dns_soa_serial: int | None | Unset = UNSET
    dns_spf_record: None | str | Unset = UNSET
    dns_spf_valid: bool | None | Unset = UNSET
    dns_txt_monitoring_enabled: bool | None | Unset = False
    domain_alert_channel_ids: None | str | Unset = UNSET
    domain_alert_days: None | str | Unset = "30,14,7"
    domain_alert_enabled: bool | None | Unset = False
    domain_expiry: None | str | Unset = UNSET
    domain_registrar: None | str | Unset = UNSET
    effective_interval: int | None | Unset = UNSET
    escalation_policy_id: int | None | Unset = UNSET
    escalation_policy_name: None | str | Unset = UNSET
    expected_status_codes: list[int] | Unset = UNSET
    flap_detection_enabled: bool | None | Unset = False
    flap_threshold: int | None | Unset = 5
    flap_window_minutes: int | None | Unset = 10
    ftp_passive: bool | None | Unset = True
    ftp_password: None | str | Unset = UNSET
    ftp_path: None | str | Unset = UNSET
    ftp_protocol: None | str | Unset = "FTP"
    ftp_username: None | str | Unset = UNSET
    geo_content_consistency_enabled: bool | None | Unset = False
    geo_excluded_locations: list[int] | None | Unset = UNSET
    geo_monitoring_enabled: bool | None | Unset = UNSET
    grace_period: int | Unset = 3600
    host: None | str | Unset = UNSET
    http_body: None | str | Unset = UNSET
    http_body_type: None | str | Unset = "none"
    http_follow_redirects: bool | None | Unset = True
    http_form_check_after_login_url: None | str | Unset = UNSET
    http_form_login_enabled: bool | None | Unset = False
    http_form_login_success_text: None | str | Unset = UNSET
    http_form_login_url: None | str | Unset = UNSET
    http_headers: CheckResponseHttpHeadersType0 | None | Unset = UNSET
    http_method: None | str | Unset = "GET"
    interval: int | Unset = 86400
    interval_clamped: bool | Unset = False
    is_active: bool | Unset = True
    last_duration: int | None | Unset = UNSET
    last_ping: None | str | Unset = UNSET
    last_ping_ip: None | str | Unset = UNSET
    last_ping_user_agent: None | str | Unset = UNSET
    last_start: None | str | Unset = UNSET
    mail_blacklist_servers: None | str | Unset = UNSET
    mail_check_blacklist: bool | None | Unset = UNSET
    mail_check_dkim: bool | None | Unset = UNSET
    mail_check_dmarc: bool | None | Unset = UNSET
    mail_check_ptr: bool | None | Unset = UNSET
    mail_check_spf: bool | None | Unset = UNSET
    mail_dkim_selectors: None | str | Unset = UNSET
    mail_domain: None | str | Unset = UNSET
    mail_grade: None | str | Unset = UNSET
    mail_imap_enabled: bool | None | Unset = UNSET
    mail_imap_port: int | None | Unset = UNSET
    mail_imap_ssl: bool | None | Unset = UNSET
    mail_pop3_enabled: bool | None | Unset = UNSET
    mail_pop3_port: int | None | Unset = UNSET
    mail_pop3_ssl: bool | None | Unset = UNSET
    mail_results: CheckResponseMailResultsType0 | None | Unset = UNSET
    mail_score: int | None | Unset = UNSET
    mail_smtp_enabled: bool | None | Unset = UNSET
    mail_smtp_open_relay: bool | None | Unset = UNSET
    mail_smtp_port: int | None | Unset = UNSET
    mail_smtp_starttls: bool | None | Unset = UNSET
    no_fresh_data: bool | Unset = False
    oidc_config: CheckResponseOidcConfigType0 | None | Unset = UNSET
    oidc_realm_statuses: CheckResponseOidcRealmStatusesType0 | None | Unset = UNSET
    organization_id: int | None | Unset = UNSET
    organization_name: None | str | Unset = UNSET
    owner_email: None | str | Unset = UNSET
    pagespeed_budget_load_ms: int | None | Unset = UNSET
    pagespeed_budget_score: int | None | Unset = UNSET
    pagespeed_budget_size_kb: int | None | Unset = UNSET
    pagespeed_enabled: bool | None | Unset = UNSET
    pagespeed_excluded_locations: list[int] | None | Unset = UNSET
    pagespeed_grade: None | str | Unset = UNSET
    pagespeed_interval: int | None | Unset = UNSET
    pagespeed_results: CheckResponsePagespeedResultsType0 | None | Unset = UNSET
    pagespeed_score: int | None | Unset = UNSET
    paused_at: None | str | Unset = UNSET
    paused_reason: None | str | Unset = UNSET
    ping_count: int | None | Unset = 3
    port: int | None | Unset = UNSET
    project_id: int | None | Unset = UNSET
    project_name: None | str | Unset = UNSET
    response_assertions: list[Any] | None | Unset = UNSET
    response_time: int | None | Unset = UNSET
    runbook_url: None | str | Unset = UNSET
    schedule_type: ScheduleType | Unset = UNSET
    security_headers_grade: None | str | Unset = UNSET
    security_headers_score: int | None | Unset = UNSET
    service_id: int | None | Unset = UNSET
    ssl_alert_channel_ids: None | str | Unset = UNSET
    ssl_alert_days: None | str | Unset = "30,14,3"
    ssl_alert_enabled: bool | None | Unset = False
    ssl_caa_has_record: bool | None | Unset = UNSET
    ssl_caa_records: None | str | Unset = UNSET
    ssl_caa_status: None | str | Unset = UNSET
    ssl_caa_valid: bool | None | Unset = UNSET
    ssl_chain_error: None | str | Unset = UNSET
    ssl_chain_valid: bool | None | Unset = UNSET
    ssl_chain_warning: None | str | Unset = UNSET
    ssl_cipher_strength: int | None | Unset = UNSET
    ssl_cipher_suite: None | str | Unset = UNSET
    ssl_expiry: None | str | Unset = UNSET
    ssl_hsts_enabled: bool | None | Unset = UNSET
    ssl_hsts_max_age: int | None | Unset = UNSET
    ssl_issuer: None | str | Unset = UNSET
    ssl_tls_version: None | str | Unset = UNSET
    ssl_verify: bool | None | Unset = True
    timeout: int | None | Unset = 5
    traceroute_on_timeout: bool | None | Unset = True
    type_: str | Unset = "heartbeat"
    url: None | str | Unset = UNSET
    user_id: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.bot_ua_state_response import BotUaStateResponse
        from ..models.check_response_agent_location_statuses_type_0 import (
            CheckResponseAgentLocationStatusesType0,
        )
        from ..models.check_response_agent_names_type_0 import (
            CheckResponseAgentNamesType0,
        )
        from ..models.check_response_api_scenario_secrets_type_0 import (
            CheckResponseApiScenarioSecretsType0,
        )
        from ..models.check_response_api_scenario_steps_type_0 import (
            CheckResponseApiScenarioStepsType0,
        )
        from ..models.check_response_check_source_critical_type_0 import (
            CheckResponseCheckSourceCriticalType0,
        )
        from ..models.check_response_dns_approved_snapshot_type_0 import (
            CheckResponseDnsApprovedSnapshotType0,
        )
        from ..models.check_response_dns_records_config_type_0 import (
            CheckResponseDnsRecordsConfigType0,
        )
        from ..models.check_response_dns_records_results_type_0 import (
            CheckResponseDnsRecordsResultsType0,
        )
        from ..models.check_response_http_headers_type_0 import (
            CheckResponseHttpHeadersType0,
        )
        from ..models.check_response_mail_results_type_0 import (
            CheckResponseMailResultsType0,
        )
        from ..models.check_response_oidc_config_type_0 import (
            CheckResponseOidcConfigType0,
        )
        from ..models.check_response_oidc_realm_statuses_type_0 import (
            CheckResponseOidcRealmStatusesType0,
        )
        from ..models.check_response_pagespeed_results_type_0 import (
            CheckResponsePagespeedResultsType0,
        )

        created_at = self.created_at

        id = self.id

        name = self.name

        status = self.status.value

        updated_at = self.updated_at

        uuid = self.uuid

        agent_location_statuses: dict[str, Any] | None | Unset
        if isinstance(self.agent_location_statuses, Unset):
            agent_location_statuses = UNSET
        elif isinstance(
            self.agent_location_statuses, CheckResponseAgentLocationStatusesType0
        ):
            agent_location_statuses = self.agent_location_statuses.to_dict()
        else:
            agent_location_statuses = self.agent_location_statuses

        agent_names: dict[str, Any] | None | Unset
        if isinstance(self.agent_names, Unset):
            agent_names = UNSET
        elif isinstance(self.agent_names, CheckResponseAgentNamesType0):
            agent_names = self.agent_names.to_dict()
        else:
            agent_names = self.agent_names

        agent_sources: list[dict[str, Any]] | None | Unset
        if isinstance(self.agent_sources, Unset):
            agent_sources = UNSET
        elif isinstance(self.agent_sources, list):
            agent_sources = []
            for agent_sources_type_0_item_data in self.agent_sources:
                agent_sources_type_0_item = agent_sources_type_0_item_data.to_dict()
                agent_sources.append(agent_sources_type_0_item)

        else:
            agent_sources = self.agent_sources

        alert_after_failures: int | None | Unset
        if isinstance(self.alert_after_failures, Unset):
            alert_after_failures = UNSET
        else:
            alert_after_failures = self.alert_after_failures

        api_scenario_secret_keys: list[str] | None | Unset
        if isinstance(self.api_scenario_secret_keys, Unset):
            api_scenario_secret_keys = UNSET
        elif isinstance(self.api_scenario_secret_keys, list):
            api_scenario_secret_keys = self.api_scenario_secret_keys

        else:
            api_scenario_secret_keys = self.api_scenario_secret_keys

        api_scenario_secrets: dict[str, Any] | None | Unset
        if isinstance(self.api_scenario_secrets, Unset):
            api_scenario_secrets = UNSET
        elif isinstance(
            self.api_scenario_secrets, CheckResponseApiScenarioSecretsType0
        ):
            api_scenario_secrets = self.api_scenario_secrets.to_dict()
        else:
            api_scenario_secrets = self.api_scenario_secrets

        api_scenario_steps: dict[str, Any] | None | Unset
        if isinstance(self.api_scenario_steps, Unset):
            api_scenario_steps = UNSET
        elif isinstance(self.api_scenario_steps, CheckResponseApiScenarioStepsType0):
            api_scenario_steps = self.api_scenario_steps.to_dict()
        else:
            api_scenario_steps = self.api_scenario_steps

        assigned_agent_id: int | None | Unset
        if isinstance(self.assigned_agent_id, Unset):
            assigned_agent_id = UNSET
        else:
            assigned_agent_id = self.assigned_agent_id

        assigned_agent_ids: list[int] | None | Unset
        if isinstance(self.assigned_agent_ids, Unset):
            assigned_agent_ids = UNSET
        elif isinstance(self.assigned_agent_ids, list):
            assigned_agent_ids = self.assigned_agent_ids

        else:
            assigned_agent_ids = self.assigned_agent_ids

        assigned_agent_mode: None | str | Unset
        if isinstance(self.assigned_agent_mode, Unset):
            assigned_agent_mode = UNSET
        else:
            assigned_agent_mode = self.assigned_agent_mode

        assigned_agent_name: None | str | Unset
        if isinstance(self.assigned_agent_name, Unset):
            assigned_agent_name = UNSET
        else:
            assigned_agent_name = self.assigned_agent_name

        auth_bearer_token: None | str | Unset
        if isinstance(self.auth_bearer_token, Unset):
            auth_bearer_token = UNSET
        else:
            auth_bearer_token = self.auth_bearer_token

        auth_method: str | Unset = UNSET
        if not isinstance(self.auth_method, Unset):
            auth_method = self.auth_method.value

        auth_password: None | str | Unset
        if isinstance(self.auth_password, Unset):
            auth_password = UNSET
        else:
            auth_password = self.auth_password

        auth_username: None | str | Unset
        if isinstance(self.auth_username, Unset):
            auth_username = UNSET
        else:
            auth_username = self.auth_username

        badge_id: None | str | Unset
        if isinstance(self.badge_id, Unset):
            badge_id = UNSET
        else:
            badge_id = self.badge_id

        bot_ua_comparison_enabled: bool | None | Unset
        if isinstance(self.bot_ua_comparison_enabled, Unset):
            bot_ua_comparison_enabled = UNSET
        else:
            bot_ua_comparison_enabled = self.bot_ua_comparison_enabled

        bot_ua_interval: int | None | Unset
        if isinstance(self.bot_ua_interval, Unset):
            bot_ua_interval = UNSET
        else:
            bot_ua_interval = self.bot_ua_interval

        bot_ua_state: dict[str, Any] | None | Unset
        if isinstance(self.bot_ua_state, Unset):
            bot_ua_state = UNSET
        elif isinstance(self.bot_ua_state, BotUaStateResponse):
            bot_ua_state = self.bot_ua_state.to_dict()
        else:
            bot_ua_state = self.bot_ua_state

        check_source_critical: dict[str, Any] | None | Unset
        if isinstance(self.check_source_critical, Unset):
            check_source_critical = UNSET
        elif isinstance(
            self.check_source_critical, CheckResponseCheckSourceCriticalType0
        ):
            check_source_critical = self.check_source_critical.to_dict()
        else:
            check_source_critical = self.check_source_critical

        content_baseline_empty: bool | None | Unset
        if isinstance(self.content_baseline_empty, Unset):
            content_baseline_empty = UNSET
        else:
            content_baseline_empty = self.content_baseline_empty

        content_change_enabled: bool | None | Unset
        if isinstance(self.content_change_enabled, Unset):
            content_change_enabled = UNSET
        else:
            content_change_enabled = self.content_change_enabled

        content_change_severity: None | str | Unset
        if isinstance(self.content_change_severity, Unset):
            content_change_severity = UNSET
        else:
            content_change_severity = self.content_change_severity

        content_ignore_patterns: list[str] | None | Unset
        if isinstance(self.content_ignore_patterns, Unset):
            content_ignore_patterns = UNSET
        elif isinstance(self.content_ignore_patterns, list):
            content_ignore_patterns = self.content_ignore_patterns

        else:
            content_ignore_patterns = self.content_ignore_patterns

        content_match_attribute: None | str | Unset
        if isinstance(self.content_match_attribute, Unset):
            content_match_attribute = UNSET
        else:
            content_match_attribute = self.content_match_attribute

        content_match_case_sensitive: bool | None | Unset
        if isinstance(self.content_match_case_sensitive, Unset):
            content_match_case_sensitive = UNSET
        else:
            content_match_case_sensitive = self.content_match_case_sensitive

        content_match_enabled: bool | None | Unset
        if isinstance(self.content_match_enabled, Unset):
            content_match_enabled = UNSET
        else:
            content_match_enabled = self.content_match_enabled

        content_match_extract: None | str | Unset
        if isinstance(self.content_match_extract, Unset):
            content_match_extract = UNSET
        else:
            content_match_extract = self.content_match_extract

        content_match_selector: None | str | Unset
        if isinstance(self.content_match_selector, Unset):
            content_match_selector = UNSET
        else:
            content_match_selector = self.content_match_selector

        content_match_text: None | str | Unset
        if isinstance(self.content_match_text, Unset):
            content_match_text = UNSET
        else:
            content_match_text = self.content_match_text

        content_match_type: None | str | Unset
        if isinstance(self.content_match_type, Unset):
            content_match_type = UNSET
        else:
            content_match_type = self.content_match_type

        content_unstable: bool | None | Unset
        if isinstance(self.content_unstable, Unset):
            content_unstable = UNSET
        else:
            content_unstable = self.content_unstable

        cron_expression: None | str | Unset
        if isinstance(self.cron_expression, Unset):
            cron_expression = UNSET
        else:
            cron_expression = self.cron_expression

        cron_timezone: None | str | Unset
        if isinstance(self.cron_timezone, Unset):
            cron_timezone = UNSET
        else:
            cron_timezone = self.cron_timezone

        current_run_id: None | str | Unset
        if isinstance(self.current_run_id, Unset):
            current_run_id = UNSET
        else:
            current_run_id = self.current_run_id

        db_expected_result: None | str | Unset
        if isinstance(self.db_expected_result, Unset):
            db_expected_result = UNSET
        else:
            db_expected_result = self.db_expected_result

        db_host: None | str | Unset
        if isinstance(self.db_host, Unset):
            db_host = UNSET
        else:
            db_host = self.db_host

        db_name: None | str | Unset
        if isinstance(self.db_name, Unset):
            db_name = UNSET
        else:
            db_name = self.db_name

        db_password: None | str | Unset
        if isinstance(self.db_password, Unset):
            db_password = UNSET
        else:
            db_password = self.db_password

        db_port: int | None | Unset
        if isinstance(self.db_port, Unset):
            db_port = UNSET
        else:
            db_port = self.db_port

        db_query: None | str | Unset
        if isinstance(self.db_query, Unset):
            db_query = UNSET
        else:
            db_query = self.db_query

        db_ssl_enabled: bool | None | Unset
        if isinstance(self.db_ssl_enabled, Unset):
            db_ssl_enabled = UNSET
        else:
            db_ssl_enabled = self.db_ssl_enabled

        db_type: None | str | Unset
        if isinstance(self.db_type, Unset):
            db_type = UNSET
        else:
            db_type = self.db_type

        db_username: None | str | Unset
        if isinstance(self.db_username, Unset):
            db_username = UNSET
        else:
            db_username = self.db_username

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        dns_approved_snapshot: dict[str, Any] | None | Unset
        if isinstance(self.dns_approved_snapshot, Unset):
            dns_approved_snapshot = UNSET
        elif isinstance(
            self.dns_approved_snapshot, CheckResponseDnsApprovedSnapshotType0
        ):
            dns_approved_snapshot = self.dns_approved_snapshot.to_dict()
        else:
            dns_approved_snapshot = self.dns_approved_snapshot

        dns_change_alert_channel_ids: None | str | Unset
        if isinstance(self.dns_change_alert_channel_ids, Unset):
            dns_change_alert_channel_ids = UNSET
        else:
            dns_change_alert_channel_ids = self.dns_change_alert_channel_ids

        dns_change_detection_enabled: bool | None | Unset
        if isinstance(self.dns_change_detection_enabled, Unset):
            dns_change_detection_enabled = UNSET
        else:
            dns_change_detection_enabled = self.dns_change_detection_enabled

        dns_dkim_record: None | str | Unset
        if isinstance(self.dns_dkim_record, Unset):
            dns_dkim_record = UNSET
        else:
            dns_dkim_record = self.dns_dkim_record

        dns_dkim_selector: None | str | Unset
        if isinstance(self.dns_dkim_selector, Unset):
            dns_dkim_selector = UNSET
        else:
            dns_dkim_selector = self.dns_dkim_selector

        dns_dkim_valid: bool | None | Unset
        if isinstance(self.dns_dkim_valid, Unset):
            dns_dkim_valid = UNSET
        else:
            dns_dkim_valid = self.dns_dkim_valid

        dns_dmarc_policy: None | str | Unset
        if isinstance(self.dns_dmarc_policy, Unset):
            dns_dmarc_policy = UNSET
        else:
            dns_dmarc_policy = self.dns_dmarc_policy

        dns_dmarc_record: None | str | Unset
        if isinstance(self.dns_dmarc_record, Unset):
            dns_dmarc_record = UNSET
        else:
            dns_dmarc_record = self.dns_dmarc_record

        dns_dnssec_enabled: bool | None | Unset
        if isinstance(self.dns_dnssec_enabled, Unset):
            dns_dnssec_enabled = UNSET
        else:
            dns_dnssec_enabled = self.dns_dnssec_enabled

        dns_expected_ips: list[str] | None | Unset
        if isinstance(self.dns_expected_ips, Unset):
            dns_expected_ips = UNSET
        elif isinstance(self.dns_expected_ips, list):
            dns_expected_ips = self.dns_expected_ips

        else:
            dns_expected_ips = self.dns_expected_ips

        dns_expected_value: None | str | Unset
        if isinstance(self.dns_expected_value, Unset):
            dns_expected_value = UNSET
        else:
            dns_expected_value = self.dns_expected_value

        dns_hijack_alert_channel_ids: None | str | Unset
        if isinstance(self.dns_hijack_alert_channel_ids, Unset):
            dns_hijack_alert_channel_ids = UNSET
        else:
            dns_hijack_alert_channel_ids = self.dns_hijack_alert_channel_ids

        dns_hijack_alert_enabled: bool | None | Unset
        if isinstance(self.dns_hijack_alert_enabled, Unset):
            dns_hijack_alert_enabled = UNSET
        else:
            dns_hijack_alert_enabled = self.dns_hijack_alert_enabled

        dns_multi_record_enabled: bool | None | Unset
        if isinstance(self.dns_multi_record_enabled, Unset):
            dns_multi_record_enabled = UNSET
        else:
            dns_multi_record_enabled = self.dns_multi_record_enabled

        dns_record_type: None | str | Unset
        if isinstance(self.dns_record_type, Unset):
            dns_record_type = UNSET
        else:
            dns_record_type = self.dns_record_type

        dns_records_config: dict[str, Any] | None | Unset
        if isinstance(self.dns_records_config, Unset):
            dns_records_config = UNSET
        elif isinstance(self.dns_records_config, CheckResponseDnsRecordsConfigType0):
            dns_records_config = self.dns_records_config.to_dict()
        else:
            dns_records_config = self.dns_records_config

        dns_records_results: dict[str, Any] | None | Unset
        if isinstance(self.dns_records_results, Unset):
            dns_records_results = UNSET
        elif isinstance(self.dns_records_results, CheckResponseDnsRecordsResultsType0):
            dns_records_results = self.dns_records_results.to_dict()
        else:
            dns_records_results = self.dns_records_results

        dns_server: None | str | Unset
        if isinstance(self.dns_server, Unset):
            dns_server = UNSET
        else:
            dns_server = self.dns_server

        dns_soa_alert_on_change: bool | None | Unset
        if isinstance(self.dns_soa_alert_on_change, Unset):
            dns_soa_alert_on_change = UNSET
        else:
            dns_soa_alert_on_change = self.dns_soa_alert_on_change

        dns_soa_expire: int | None | Unset
        if isinstance(self.dns_soa_expire, Unset):
            dns_soa_expire = UNSET
        else:
            dns_soa_expire = self.dns_soa_expire

        dns_soa_primary_ns: None | str | Unset
        if isinstance(self.dns_soa_primary_ns, Unset):
            dns_soa_primary_ns = UNSET
        else:
            dns_soa_primary_ns = self.dns_soa_primary_ns

        dns_soa_refresh: int | None | Unset
        if isinstance(self.dns_soa_refresh, Unset):
            dns_soa_refresh = UNSET
        else:
            dns_soa_refresh = self.dns_soa_refresh

        dns_soa_retry: int | None | Unset
        if isinstance(self.dns_soa_retry, Unset):
            dns_soa_retry = UNSET
        else:
            dns_soa_retry = self.dns_soa_retry

        dns_soa_serial: int | None | Unset
        if isinstance(self.dns_soa_serial, Unset):
            dns_soa_serial = UNSET
        else:
            dns_soa_serial = self.dns_soa_serial

        dns_spf_record: None | str | Unset
        if isinstance(self.dns_spf_record, Unset):
            dns_spf_record = UNSET
        else:
            dns_spf_record = self.dns_spf_record

        dns_spf_valid: bool | None | Unset
        if isinstance(self.dns_spf_valid, Unset):
            dns_spf_valid = UNSET
        else:
            dns_spf_valid = self.dns_spf_valid

        dns_txt_monitoring_enabled: bool | None | Unset
        if isinstance(self.dns_txt_monitoring_enabled, Unset):
            dns_txt_monitoring_enabled = UNSET
        else:
            dns_txt_monitoring_enabled = self.dns_txt_monitoring_enabled

        domain_alert_channel_ids: None | str | Unset
        if isinstance(self.domain_alert_channel_ids, Unset):
            domain_alert_channel_ids = UNSET
        else:
            domain_alert_channel_ids = self.domain_alert_channel_ids

        domain_alert_days: None | str | Unset
        if isinstance(self.domain_alert_days, Unset):
            domain_alert_days = UNSET
        else:
            domain_alert_days = self.domain_alert_days

        domain_alert_enabled: bool | None | Unset
        if isinstance(self.domain_alert_enabled, Unset):
            domain_alert_enabled = UNSET
        else:
            domain_alert_enabled = self.domain_alert_enabled

        domain_expiry: None | str | Unset
        if isinstance(self.domain_expiry, Unset):
            domain_expiry = UNSET
        else:
            domain_expiry = self.domain_expiry

        domain_registrar: None | str | Unset
        if isinstance(self.domain_registrar, Unset):
            domain_registrar = UNSET
        else:
            domain_registrar = self.domain_registrar

        effective_interval: int | None | Unset
        if isinstance(self.effective_interval, Unset):
            effective_interval = UNSET
        else:
            effective_interval = self.effective_interval

        escalation_policy_id: int | None | Unset
        if isinstance(self.escalation_policy_id, Unset):
            escalation_policy_id = UNSET
        else:
            escalation_policy_id = self.escalation_policy_id

        escalation_policy_name: None | str | Unset
        if isinstance(self.escalation_policy_name, Unset):
            escalation_policy_name = UNSET
        else:
            escalation_policy_name = self.escalation_policy_name

        expected_status_codes: list[int] | Unset = UNSET
        if not isinstance(self.expected_status_codes, Unset):
            expected_status_codes = self.expected_status_codes

        flap_detection_enabled: bool | None | Unset
        if isinstance(self.flap_detection_enabled, Unset):
            flap_detection_enabled = UNSET
        else:
            flap_detection_enabled = self.flap_detection_enabled

        flap_threshold: int | None | Unset
        if isinstance(self.flap_threshold, Unset):
            flap_threshold = UNSET
        else:
            flap_threshold = self.flap_threshold

        flap_window_minutes: int | None | Unset
        if isinstance(self.flap_window_minutes, Unset):
            flap_window_minutes = UNSET
        else:
            flap_window_minutes = self.flap_window_minutes

        ftp_passive: bool | None | Unset
        if isinstance(self.ftp_passive, Unset):
            ftp_passive = UNSET
        else:
            ftp_passive = self.ftp_passive

        ftp_password: None | str | Unset
        if isinstance(self.ftp_password, Unset):
            ftp_password = UNSET
        else:
            ftp_password = self.ftp_password

        ftp_path: None | str | Unset
        if isinstance(self.ftp_path, Unset):
            ftp_path = UNSET
        else:
            ftp_path = self.ftp_path

        ftp_protocol: None | str | Unset
        if isinstance(self.ftp_protocol, Unset):
            ftp_protocol = UNSET
        else:
            ftp_protocol = self.ftp_protocol

        ftp_username: None | str | Unset
        if isinstance(self.ftp_username, Unset):
            ftp_username = UNSET
        else:
            ftp_username = self.ftp_username

        geo_content_consistency_enabled: bool | None | Unset
        if isinstance(self.geo_content_consistency_enabled, Unset):
            geo_content_consistency_enabled = UNSET
        else:
            geo_content_consistency_enabled = self.geo_content_consistency_enabled

        geo_excluded_locations: list[int] | None | Unset
        if isinstance(self.geo_excluded_locations, Unset):
            geo_excluded_locations = UNSET
        elif isinstance(self.geo_excluded_locations, list):
            geo_excluded_locations = self.geo_excluded_locations

        else:
            geo_excluded_locations = self.geo_excluded_locations

        geo_monitoring_enabled: bool | None | Unset
        if isinstance(self.geo_monitoring_enabled, Unset):
            geo_monitoring_enabled = UNSET
        else:
            geo_monitoring_enabled = self.geo_monitoring_enabled

        grace_period = self.grace_period

        host: None | str | Unset
        if isinstance(self.host, Unset):
            host = UNSET
        else:
            host = self.host

        http_body: None | str | Unset
        if isinstance(self.http_body, Unset):
            http_body = UNSET
        else:
            http_body = self.http_body

        http_body_type: None | str | Unset
        if isinstance(self.http_body_type, Unset):
            http_body_type = UNSET
        else:
            http_body_type = self.http_body_type

        http_follow_redirects: bool | None | Unset
        if isinstance(self.http_follow_redirects, Unset):
            http_follow_redirects = UNSET
        else:
            http_follow_redirects = self.http_follow_redirects

        http_form_check_after_login_url: None | str | Unset
        if isinstance(self.http_form_check_after_login_url, Unset):
            http_form_check_after_login_url = UNSET
        else:
            http_form_check_after_login_url = self.http_form_check_after_login_url

        http_form_login_enabled: bool | None | Unset
        if isinstance(self.http_form_login_enabled, Unset):
            http_form_login_enabled = UNSET
        else:
            http_form_login_enabled = self.http_form_login_enabled

        http_form_login_success_text: None | str | Unset
        if isinstance(self.http_form_login_success_text, Unset):
            http_form_login_success_text = UNSET
        else:
            http_form_login_success_text = self.http_form_login_success_text

        http_form_login_url: None | str | Unset
        if isinstance(self.http_form_login_url, Unset):
            http_form_login_url = UNSET
        else:
            http_form_login_url = self.http_form_login_url

        http_headers: dict[str, Any] | None | Unset
        if isinstance(self.http_headers, Unset):
            http_headers = UNSET
        elif isinstance(self.http_headers, CheckResponseHttpHeadersType0):
            http_headers = self.http_headers.to_dict()
        else:
            http_headers = self.http_headers

        http_method: None | str | Unset
        if isinstance(self.http_method, Unset):
            http_method = UNSET
        else:
            http_method = self.http_method

        interval = self.interval

        interval_clamped = self.interval_clamped

        is_active = self.is_active

        last_duration: int | None | Unset
        if isinstance(self.last_duration, Unset):
            last_duration = UNSET
        else:
            last_duration = self.last_duration

        last_ping: None | str | Unset
        if isinstance(self.last_ping, Unset):
            last_ping = UNSET
        else:
            last_ping = self.last_ping

        last_ping_ip: None | str | Unset
        if isinstance(self.last_ping_ip, Unset):
            last_ping_ip = UNSET
        else:
            last_ping_ip = self.last_ping_ip

        last_ping_user_agent: None | str | Unset
        if isinstance(self.last_ping_user_agent, Unset):
            last_ping_user_agent = UNSET
        else:
            last_ping_user_agent = self.last_ping_user_agent

        last_start: None | str | Unset
        if isinstance(self.last_start, Unset):
            last_start = UNSET
        else:
            last_start = self.last_start

        mail_blacklist_servers: None | str | Unset
        if isinstance(self.mail_blacklist_servers, Unset):
            mail_blacklist_servers = UNSET
        else:
            mail_blacklist_servers = self.mail_blacklist_servers

        mail_check_blacklist: bool | None | Unset
        if isinstance(self.mail_check_blacklist, Unset):
            mail_check_blacklist = UNSET
        else:
            mail_check_blacklist = self.mail_check_blacklist

        mail_check_dkim: bool | None | Unset
        if isinstance(self.mail_check_dkim, Unset):
            mail_check_dkim = UNSET
        else:
            mail_check_dkim = self.mail_check_dkim

        mail_check_dmarc: bool | None | Unset
        if isinstance(self.mail_check_dmarc, Unset):
            mail_check_dmarc = UNSET
        else:
            mail_check_dmarc = self.mail_check_dmarc

        mail_check_ptr: bool | None | Unset
        if isinstance(self.mail_check_ptr, Unset):
            mail_check_ptr = UNSET
        else:
            mail_check_ptr = self.mail_check_ptr

        mail_check_spf: bool | None | Unset
        if isinstance(self.mail_check_spf, Unset):
            mail_check_spf = UNSET
        else:
            mail_check_spf = self.mail_check_spf

        mail_dkim_selectors: None | str | Unset
        if isinstance(self.mail_dkim_selectors, Unset):
            mail_dkim_selectors = UNSET
        else:
            mail_dkim_selectors = self.mail_dkim_selectors

        mail_domain: None | str | Unset
        if isinstance(self.mail_domain, Unset):
            mail_domain = UNSET
        else:
            mail_domain = self.mail_domain

        mail_grade: None | str | Unset
        if isinstance(self.mail_grade, Unset):
            mail_grade = UNSET
        else:
            mail_grade = self.mail_grade

        mail_imap_enabled: bool | None | Unset
        if isinstance(self.mail_imap_enabled, Unset):
            mail_imap_enabled = UNSET
        else:
            mail_imap_enabled = self.mail_imap_enabled

        mail_imap_port: int | None | Unset
        if isinstance(self.mail_imap_port, Unset):
            mail_imap_port = UNSET
        else:
            mail_imap_port = self.mail_imap_port

        mail_imap_ssl: bool | None | Unset
        if isinstance(self.mail_imap_ssl, Unset):
            mail_imap_ssl = UNSET
        else:
            mail_imap_ssl = self.mail_imap_ssl

        mail_pop3_enabled: bool | None | Unset
        if isinstance(self.mail_pop3_enabled, Unset):
            mail_pop3_enabled = UNSET
        else:
            mail_pop3_enabled = self.mail_pop3_enabled

        mail_pop3_port: int | None | Unset
        if isinstance(self.mail_pop3_port, Unset):
            mail_pop3_port = UNSET
        else:
            mail_pop3_port = self.mail_pop3_port

        mail_pop3_ssl: bool | None | Unset
        if isinstance(self.mail_pop3_ssl, Unset):
            mail_pop3_ssl = UNSET
        else:
            mail_pop3_ssl = self.mail_pop3_ssl

        mail_results: dict[str, Any] | None | Unset
        if isinstance(self.mail_results, Unset):
            mail_results = UNSET
        elif isinstance(self.mail_results, CheckResponseMailResultsType0):
            mail_results = self.mail_results.to_dict()
        else:
            mail_results = self.mail_results

        mail_score: int | None | Unset
        if isinstance(self.mail_score, Unset):
            mail_score = UNSET
        else:
            mail_score = self.mail_score

        mail_smtp_enabled: bool | None | Unset
        if isinstance(self.mail_smtp_enabled, Unset):
            mail_smtp_enabled = UNSET
        else:
            mail_smtp_enabled = self.mail_smtp_enabled

        mail_smtp_open_relay: bool | None | Unset
        if isinstance(self.mail_smtp_open_relay, Unset):
            mail_smtp_open_relay = UNSET
        else:
            mail_smtp_open_relay = self.mail_smtp_open_relay

        mail_smtp_port: int | None | Unset
        if isinstance(self.mail_smtp_port, Unset):
            mail_smtp_port = UNSET
        else:
            mail_smtp_port = self.mail_smtp_port

        mail_smtp_starttls: bool | None | Unset
        if isinstance(self.mail_smtp_starttls, Unset):
            mail_smtp_starttls = UNSET
        else:
            mail_smtp_starttls = self.mail_smtp_starttls

        no_fresh_data = self.no_fresh_data

        oidc_config: dict[str, Any] | None | Unset
        if isinstance(self.oidc_config, Unset):
            oidc_config = UNSET
        elif isinstance(self.oidc_config, CheckResponseOidcConfigType0):
            oidc_config = self.oidc_config.to_dict()
        else:
            oidc_config = self.oidc_config

        oidc_realm_statuses: dict[str, Any] | None | Unset
        if isinstance(self.oidc_realm_statuses, Unset):
            oidc_realm_statuses = UNSET
        elif isinstance(self.oidc_realm_statuses, CheckResponseOidcRealmStatusesType0):
            oidc_realm_statuses = self.oidc_realm_statuses.to_dict()
        else:
            oidc_realm_statuses = self.oidc_realm_statuses

        organization_id: int | None | Unset
        if isinstance(self.organization_id, Unset):
            organization_id = UNSET
        else:
            organization_id = self.organization_id

        organization_name: None | str | Unset
        if isinstance(self.organization_name, Unset):
            organization_name = UNSET
        else:
            organization_name = self.organization_name

        owner_email: None | str | Unset
        if isinstance(self.owner_email, Unset):
            owner_email = UNSET
        else:
            owner_email = self.owner_email

        pagespeed_budget_load_ms: int | None | Unset
        if isinstance(self.pagespeed_budget_load_ms, Unset):
            pagespeed_budget_load_ms = UNSET
        else:
            pagespeed_budget_load_ms = self.pagespeed_budget_load_ms

        pagespeed_budget_score: int | None | Unset
        if isinstance(self.pagespeed_budget_score, Unset):
            pagespeed_budget_score = UNSET
        else:
            pagespeed_budget_score = self.pagespeed_budget_score

        pagespeed_budget_size_kb: int | None | Unset
        if isinstance(self.pagespeed_budget_size_kb, Unset):
            pagespeed_budget_size_kb = UNSET
        else:
            pagespeed_budget_size_kb = self.pagespeed_budget_size_kb

        pagespeed_enabled: bool | None | Unset
        if isinstance(self.pagespeed_enabled, Unset):
            pagespeed_enabled = UNSET
        else:
            pagespeed_enabled = self.pagespeed_enabled

        pagespeed_excluded_locations: list[int] | None | Unset
        if isinstance(self.pagespeed_excluded_locations, Unset):
            pagespeed_excluded_locations = UNSET
        elif isinstance(self.pagespeed_excluded_locations, list):
            pagespeed_excluded_locations = self.pagespeed_excluded_locations

        else:
            pagespeed_excluded_locations = self.pagespeed_excluded_locations

        pagespeed_grade: None | str | Unset
        if isinstance(self.pagespeed_grade, Unset):
            pagespeed_grade = UNSET
        else:
            pagespeed_grade = self.pagespeed_grade

        pagespeed_interval: int | None | Unset
        if isinstance(self.pagespeed_interval, Unset):
            pagespeed_interval = UNSET
        else:
            pagespeed_interval = self.pagespeed_interval

        pagespeed_results: dict[str, Any] | None | Unset
        if isinstance(self.pagespeed_results, Unset):
            pagespeed_results = UNSET
        elif isinstance(self.pagespeed_results, CheckResponsePagespeedResultsType0):
            pagespeed_results = self.pagespeed_results.to_dict()
        else:
            pagespeed_results = self.pagespeed_results

        pagespeed_score: int | None | Unset
        if isinstance(self.pagespeed_score, Unset):
            pagespeed_score = UNSET
        else:
            pagespeed_score = self.pagespeed_score

        paused_at: None | str | Unset
        if isinstance(self.paused_at, Unset):
            paused_at = UNSET
        else:
            paused_at = self.paused_at

        paused_reason: None | str | Unset
        if isinstance(self.paused_reason, Unset):
            paused_reason = UNSET
        else:
            paused_reason = self.paused_reason

        ping_count: int | None | Unset
        if isinstance(self.ping_count, Unset):
            ping_count = UNSET
        else:
            ping_count = self.ping_count

        port: int | None | Unset
        if isinstance(self.port, Unset):
            port = UNSET
        else:
            port = self.port

        project_id: int | None | Unset
        if isinstance(self.project_id, Unset):
            project_id = UNSET
        else:
            project_id = self.project_id

        project_name: None | str | Unset
        if isinstance(self.project_name, Unset):
            project_name = UNSET
        else:
            project_name = self.project_name

        response_assertions: list[Any] | None | Unset
        if isinstance(self.response_assertions, Unset):
            response_assertions = UNSET
        elif isinstance(self.response_assertions, list):
            response_assertions = self.response_assertions

        else:
            response_assertions = self.response_assertions

        response_time: int | None | Unset
        if isinstance(self.response_time, Unset):
            response_time = UNSET
        else:
            response_time = self.response_time

        runbook_url: None | str | Unset
        if isinstance(self.runbook_url, Unset):
            runbook_url = UNSET
        else:
            runbook_url = self.runbook_url

        schedule_type: str | Unset = UNSET
        if not isinstance(self.schedule_type, Unset):
            schedule_type = self.schedule_type.value

        security_headers_grade: None | str | Unset
        if isinstance(self.security_headers_grade, Unset):
            security_headers_grade = UNSET
        else:
            security_headers_grade = self.security_headers_grade

        security_headers_score: int | None | Unset
        if isinstance(self.security_headers_score, Unset):
            security_headers_score = UNSET
        else:
            security_headers_score = self.security_headers_score

        service_id: int | None | Unset
        if isinstance(self.service_id, Unset):
            service_id = UNSET
        else:
            service_id = self.service_id

        ssl_alert_channel_ids: None | str | Unset
        if isinstance(self.ssl_alert_channel_ids, Unset):
            ssl_alert_channel_ids = UNSET
        else:
            ssl_alert_channel_ids = self.ssl_alert_channel_ids

        ssl_alert_days: None | str | Unset
        if isinstance(self.ssl_alert_days, Unset):
            ssl_alert_days = UNSET
        else:
            ssl_alert_days = self.ssl_alert_days

        ssl_alert_enabled: bool | None | Unset
        if isinstance(self.ssl_alert_enabled, Unset):
            ssl_alert_enabled = UNSET
        else:
            ssl_alert_enabled = self.ssl_alert_enabled

        ssl_caa_has_record: bool | None | Unset
        if isinstance(self.ssl_caa_has_record, Unset):
            ssl_caa_has_record = UNSET
        else:
            ssl_caa_has_record = self.ssl_caa_has_record

        ssl_caa_records: None | str | Unset
        if isinstance(self.ssl_caa_records, Unset):
            ssl_caa_records = UNSET
        else:
            ssl_caa_records = self.ssl_caa_records

        ssl_caa_status: None | str | Unset
        if isinstance(self.ssl_caa_status, Unset):
            ssl_caa_status = UNSET
        else:
            ssl_caa_status = self.ssl_caa_status

        ssl_caa_valid: bool | None | Unset
        if isinstance(self.ssl_caa_valid, Unset):
            ssl_caa_valid = UNSET
        else:
            ssl_caa_valid = self.ssl_caa_valid

        ssl_chain_error: None | str | Unset
        if isinstance(self.ssl_chain_error, Unset):
            ssl_chain_error = UNSET
        else:
            ssl_chain_error = self.ssl_chain_error

        ssl_chain_valid: bool | None | Unset
        if isinstance(self.ssl_chain_valid, Unset):
            ssl_chain_valid = UNSET
        else:
            ssl_chain_valid = self.ssl_chain_valid

        ssl_chain_warning: None | str | Unset
        if isinstance(self.ssl_chain_warning, Unset):
            ssl_chain_warning = UNSET
        else:
            ssl_chain_warning = self.ssl_chain_warning

        ssl_cipher_strength: int | None | Unset
        if isinstance(self.ssl_cipher_strength, Unset):
            ssl_cipher_strength = UNSET
        else:
            ssl_cipher_strength = self.ssl_cipher_strength

        ssl_cipher_suite: None | str | Unset
        if isinstance(self.ssl_cipher_suite, Unset):
            ssl_cipher_suite = UNSET
        else:
            ssl_cipher_suite = self.ssl_cipher_suite

        ssl_expiry: None | str | Unset
        if isinstance(self.ssl_expiry, Unset):
            ssl_expiry = UNSET
        else:
            ssl_expiry = self.ssl_expiry

        ssl_hsts_enabled: bool | None | Unset
        if isinstance(self.ssl_hsts_enabled, Unset):
            ssl_hsts_enabled = UNSET
        else:
            ssl_hsts_enabled = self.ssl_hsts_enabled

        ssl_hsts_max_age: int | None | Unset
        if isinstance(self.ssl_hsts_max_age, Unset):
            ssl_hsts_max_age = UNSET
        else:
            ssl_hsts_max_age = self.ssl_hsts_max_age

        ssl_issuer: None | str | Unset
        if isinstance(self.ssl_issuer, Unset):
            ssl_issuer = UNSET
        else:
            ssl_issuer = self.ssl_issuer

        ssl_tls_version: None | str | Unset
        if isinstance(self.ssl_tls_version, Unset):
            ssl_tls_version = UNSET
        else:
            ssl_tls_version = self.ssl_tls_version

        ssl_verify: bool | None | Unset
        if isinstance(self.ssl_verify, Unset):
            ssl_verify = UNSET
        else:
            ssl_verify = self.ssl_verify

        timeout: int | None | Unset
        if isinstance(self.timeout, Unset):
            timeout = UNSET
        else:
            timeout = self.timeout

        traceroute_on_timeout: bool | None | Unset
        if isinstance(self.traceroute_on_timeout, Unset):
            traceroute_on_timeout = UNSET
        else:
            traceroute_on_timeout = self.traceroute_on_timeout

        type_ = self.type_

        url: None | str | Unset
        if isinstance(self.url, Unset):
            url = UNSET
        else:
            url = self.url

        user_id: int | None | Unset
        if isinstance(self.user_id, Unset):
            user_id = UNSET
        else:
            user_id = self.user_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "created_at": created_at,
                "id": id,
                "name": name,
                "status": status,
                "updated_at": updated_at,
                "uuid": uuid,
            }
        )
        if agent_location_statuses is not UNSET:
            field_dict["agent_location_statuses"] = agent_location_statuses
        if agent_names is not UNSET:
            field_dict["agent_names"] = agent_names
        if agent_sources is not UNSET:
            field_dict["agent_sources"] = agent_sources
        if alert_after_failures is not UNSET:
            field_dict["alert_after_failures"] = alert_after_failures
        if api_scenario_secret_keys is not UNSET:
            field_dict["api_scenario_secret_keys"] = api_scenario_secret_keys
        if api_scenario_secrets is not UNSET:
            field_dict["api_scenario_secrets"] = api_scenario_secrets
        if api_scenario_steps is not UNSET:
            field_dict["api_scenario_steps"] = api_scenario_steps
        if assigned_agent_id is not UNSET:
            field_dict["assigned_agent_id"] = assigned_agent_id
        if assigned_agent_ids is not UNSET:
            field_dict["assigned_agent_ids"] = assigned_agent_ids
        if assigned_agent_mode is not UNSET:
            field_dict["assigned_agent_mode"] = assigned_agent_mode
        if assigned_agent_name is not UNSET:
            field_dict["assigned_agent_name"] = assigned_agent_name
        if auth_bearer_token is not UNSET:
            field_dict["auth_bearer_token"] = auth_bearer_token
        if auth_method is not UNSET:
            field_dict["auth_method"] = auth_method
        if auth_password is not UNSET:
            field_dict["auth_password"] = auth_password
        if auth_username is not UNSET:
            field_dict["auth_username"] = auth_username
        if badge_id is not UNSET:
            field_dict["badge_id"] = badge_id
        if bot_ua_comparison_enabled is not UNSET:
            field_dict["bot_ua_comparison_enabled"] = bot_ua_comparison_enabled
        if bot_ua_interval is not UNSET:
            field_dict["bot_ua_interval"] = bot_ua_interval
        if bot_ua_state is not UNSET:
            field_dict["bot_ua_state"] = bot_ua_state
        if check_source_critical is not UNSET:
            field_dict["check_source_critical"] = check_source_critical
        if content_baseline_empty is not UNSET:
            field_dict["content_baseline_empty"] = content_baseline_empty
        if content_change_enabled is not UNSET:
            field_dict["content_change_enabled"] = content_change_enabled
        if content_change_severity is not UNSET:
            field_dict["content_change_severity"] = content_change_severity
        if content_ignore_patterns is not UNSET:
            field_dict["content_ignore_patterns"] = content_ignore_patterns
        if content_match_attribute is not UNSET:
            field_dict["content_match_attribute"] = content_match_attribute
        if content_match_case_sensitive is not UNSET:
            field_dict["content_match_case_sensitive"] = content_match_case_sensitive
        if content_match_enabled is not UNSET:
            field_dict["content_match_enabled"] = content_match_enabled
        if content_match_extract is not UNSET:
            field_dict["content_match_extract"] = content_match_extract
        if content_match_selector is not UNSET:
            field_dict["content_match_selector"] = content_match_selector
        if content_match_text is not UNSET:
            field_dict["content_match_text"] = content_match_text
        if content_match_type is not UNSET:
            field_dict["content_match_type"] = content_match_type
        if content_unstable is not UNSET:
            field_dict["content_unstable"] = content_unstable
        if cron_expression is not UNSET:
            field_dict["cron_expression"] = cron_expression
        if cron_timezone is not UNSET:
            field_dict["cron_timezone"] = cron_timezone
        if current_run_id is not UNSET:
            field_dict["current_run_id"] = current_run_id
        if db_expected_result is not UNSET:
            field_dict["db_expected_result"] = db_expected_result
        if db_host is not UNSET:
            field_dict["db_host"] = db_host
        if db_name is not UNSET:
            field_dict["db_name"] = db_name
        if db_password is not UNSET:
            field_dict["db_password"] = db_password
        if db_port is not UNSET:
            field_dict["db_port"] = db_port
        if db_query is not UNSET:
            field_dict["db_query"] = db_query
        if db_ssl_enabled is not UNSET:
            field_dict["db_ssl_enabled"] = db_ssl_enabled
        if db_type is not UNSET:
            field_dict["db_type"] = db_type
        if db_username is not UNSET:
            field_dict["db_username"] = db_username
        if description is not UNSET:
            field_dict["description"] = description
        if dns_approved_snapshot is not UNSET:
            field_dict["dns_approved_snapshot"] = dns_approved_snapshot
        if dns_change_alert_channel_ids is not UNSET:
            field_dict["dns_change_alert_channel_ids"] = dns_change_alert_channel_ids
        if dns_change_detection_enabled is not UNSET:
            field_dict["dns_change_detection_enabled"] = dns_change_detection_enabled
        if dns_dkim_record is not UNSET:
            field_dict["dns_dkim_record"] = dns_dkim_record
        if dns_dkim_selector is not UNSET:
            field_dict["dns_dkim_selector"] = dns_dkim_selector
        if dns_dkim_valid is not UNSET:
            field_dict["dns_dkim_valid"] = dns_dkim_valid
        if dns_dmarc_policy is not UNSET:
            field_dict["dns_dmarc_policy"] = dns_dmarc_policy
        if dns_dmarc_record is not UNSET:
            field_dict["dns_dmarc_record"] = dns_dmarc_record
        if dns_dnssec_enabled is not UNSET:
            field_dict["dns_dnssec_enabled"] = dns_dnssec_enabled
        if dns_expected_ips is not UNSET:
            field_dict["dns_expected_ips"] = dns_expected_ips
        if dns_expected_value is not UNSET:
            field_dict["dns_expected_value"] = dns_expected_value
        if dns_hijack_alert_channel_ids is not UNSET:
            field_dict["dns_hijack_alert_channel_ids"] = dns_hijack_alert_channel_ids
        if dns_hijack_alert_enabled is not UNSET:
            field_dict["dns_hijack_alert_enabled"] = dns_hijack_alert_enabled
        if dns_multi_record_enabled is not UNSET:
            field_dict["dns_multi_record_enabled"] = dns_multi_record_enabled
        if dns_record_type is not UNSET:
            field_dict["dns_record_type"] = dns_record_type
        if dns_records_config is not UNSET:
            field_dict["dns_records_config"] = dns_records_config
        if dns_records_results is not UNSET:
            field_dict["dns_records_results"] = dns_records_results
        if dns_server is not UNSET:
            field_dict["dns_server"] = dns_server
        if dns_soa_alert_on_change is not UNSET:
            field_dict["dns_soa_alert_on_change"] = dns_soa_alert_on_change
        if dns_soa_expire is not UNSET:
            field_dict["dns_soa_expire"] = dns_soa_expire
        if dns_soa_primary_ns is not UNSET:
            field_dict["dns_soa_primary_ns"] = dns_soa_primary_ns
        if dns_soa_refresh is not UNSET:
            field_dict["dns_soa_refresh"] = dns_soa_refresh
        if dns_soa_retry is not UNSET:
            field_dict["dns_soa_retry"] = dns_soa_retry
        if dns_soa_serial is not UNSET:
            field_dict["dns_soa_serial"] = dns_soa_serial
        if dns_spf_record is not UNSET:
            field_dict["dns_spf_record"] = dns_spf_record
        if dns_spf_valid is not UNSET:
            field_dict["dns_spf_valid"] = dns_spf_valid
        if dns_txt_monitoring_enabled is not UNSET:
            field_dict["dns_txt_monitoring_enabled"] = dns_txt_monitoring_enabled
        if domain_alert_channel_ids is not UNSET:
            field_dict["domain_alert_channel_ids"] = domain_alert_channel_ids
        if domain_alert_days is not UNSET:
            field_dict["domain_alert_days"] = domain_alert_days
        if domain_alert_enabled is not UNSET:
            field_dict["domain_alert_enabled"] = domain_alert_enabled
        if domain_expiry is not UNSET:
            field_dict["domain_expiry"] = domain_expiry
        if domain_registrar is not UNSET:
            field_dict["domain_registrar"] = domain_registrar
        if effective_interval is not UNSET:
            field_dict["effective_interval"] = effective_interval
        if escalation_policy_id is not UNSET:
            field_dict["escalation_policy_id"] = escalation_policy_id
        if escalation_policy_name is not UNSET:
            field_dict["escalation_policy_name"] = escalation_policy_name
        if expected_status_codes is not UNSET:
            field_dict["expected_status_codes"] = expected_status_codes
        if flap_detection_enabled is not UNSET:
            field_dict["flap_detection_enabled"] = flap_detection_enabled
        if flap_threshold is not UNSET:
            field_dict["flap_threshold"] = flap_threshold
        if flap_window_minutes is not UNSET:
            field_dict["flap_window_minutes"] = flap_window_minutes
        if ftp_passive is not UNSET:
            field_dict["ftp_passive"] = ftp_passive
        if ftp_password is not UNSET:
            field_dict["ftp_password"] = ftp_password
        if ftp_path is not UNSET:
            field_dict["ftp_path"] = ftp_path
        if ftp_protocol is not UNSET:
            field_dict["ftp_protocol"] = ftp_protocol
        if ftp_username is not UNSET:
            field_dict["ftp_username"] = ftp_username
        if geo_content_consistency_enabled is not UNSET:
            field_dict["geo_content_consistency_enabled"] = (
                geo_content_consistency_enabled
            )
        if geo_excluded_locations is not UNSET:
            field_dict["geo_excluded_locations"] = geo_excluded_locations
        if geo_monitoring_enabled is not UNSET:
            field_dict["geo_monitoring_enabled"] = geo_monitoring_enabled
        if grace_period is not UNSET:
            field_dict["grace_period"] = grace_period
        if host is not UNSET:
            field_dict["host"] = host
        if http_body is not UNSET:
            field_dict["http_body"] = http_body
        if http_body_type is not UNSET:
            field_dict["http_body_type"] = http_body_type
        if http_follow_redirects is not UNSET:
            field_dict["http_follow_redirects"] = http_follow_redirects
        if http_form_check_after_login_url is not UNSET:
            field_dict["http_form_check_after_login_url"] = (
                http_form_check_after_login_url
            )
        if http_form_login_enabled is not UNSET:
            field_dict["http_form_login_enabled"] = http_form_login_enabled
        if http_form_login_success_text is not UNSET:
            field_dict["http_form_login_success_text"] = http_form_login_success_text
        if http_form_login_url is not UNSET:
            field_dict["http_form_login_url"] = http_form_login_url
        if http_headers is not UNSET:
            field_dict["http_headers"] = http_headers
        if http_method is not UNSET:
            field_dict["http_method"] = http_method
        if interval is not UNSET:
            field_dict["interval"] = interval
        if interval_clamped is not UNSET:
            field_dict["interval_clamped"] = interval_clamped
        if is_active is not UNSET:
            field_dict["is_active"] = is_active
        if last_duration is not UNSET:
            field_dict["last_duration"] = last_duration
        if last_ping is not UNSET:
            field_dict["last_ping"] = last_ping
        if last_ping_ip is not UNSET:
            field_dict["last_ping_ip"] = last_ping_ip
        if last_ping_user_agent is not UNSET:
            field_dict["last_ping_user_agent"] = last_ping_user_agent
        if last_start is not UNSET:
            field_dict["last_start"] = last_start
        if mail_blacklist_servers is not UNSET:
            field_dict["mail_blacklist_servers"] = mail_blacklist_servers
        if mail_check_blacklist is not UNSET:
            field_dict["mail_check_blacklist"] = mail_check_blacklist
        if mail_check_dkim is not UNSET:
            field_dict["mail_check_dkim"] = mail_check_dkim
        if mail_check_dmarc is not UNSET:
            field_dict["mail_check_dmarc"] = mail_check_dmarc
        if mail_check_ptr is not UNSET:
            field_dict["mail_check_ptr"] = mail_check_ptr
        if mail_check_spf is not UNSET:
            field_dict["mail_check_spf"] = mail_check_spf
        if mail_dkim_selectors is not UNSET:
            field_dict["mail_dkim_selectors"] = mail_dkim_selectors
        if mail_domain is not UNSET:
            field_dict["mail_domain"] = mail_domain
        if mail_grade is not UNSET:
            field_dict["mail_grade"] = mail_grade
        if mail_imap_enabled is not UNSET:
            field_dict["mail_imap_enabled"] = mail_imap_enabled
        if mail_imap_port is not UNSET:
            field_dict["mail_imap_port"] = mail_imap_port
        if mail_imap_ssl is not UNSET:
            field_dict["mail_imap_ssl"] = mail_imap_ssl
        if mail_pop3_enabled is not UNSET:
            field_dict["mail_pop3_enabled"] = mail_pop3_enabled
        if mail_pop3_port is not UNSET:
            field_dict["mail_pop3_port"] = mail_pop3_port
        if mail_pop3_ssl is not UNSET:
            field_dict["mail_pop3_ssl"] = mail_pop3_ssl
        if mail_results is not UNSET:
            field_dict["mail_results"] = mail_results
        if mail_score is not UNSET:
            field_dict["mail_score"] = mail_score
        if mail_smtp_enabled is not UNSET:
            field_dict["mail_smtp_enabled"] = mail_smtp_enabled
        if mail_smtp_open_relay is not UNSET:
            field_dict["mail_smtp_open_relay"] = mail_smtp_open_relay
        if mail_smtp_port is not UNSET:
            field_dict["mail_smtp_port"] = mail_smtp_port
        if mail_smtp_starttls is not UNSET:
            field_dict["mail_smtp_starttls"] = mail_smtp_starttls
        if no_fresh_data is not UNSET:
            field_dict["no_fresh_data"] = no_fresh_data
        if oidc_config is not UNSET:
            field_dict["oidc_config"] = oidc_config
        if oidc_realm_statuses is not UNSET:
            field_dict["oidc_realm_statuses"] = oidc_realm_statuses
        if organization_id is not UNSET:
            field_dict["organization_id"] = organization_id
        if organization_name is not UNSET:
            field_dict["organization_name"] = organization_name
        if owner_email is not UNSET:
            field_dict["owner_email"] = owner_email
        if pagespeed_budget_load_ms is not UNSET:
            field_dict["pagespeed_budget_load_ms"] = pagespeed_budget_load_ms
        if pagespeed_budget_score is not UNSET:
            field_dict["pagespeed_budget_score"] = pagespeed_budget_score
        if pagespeed_budget_size_kb is not UNSET:
            field_dict["pagespeed_budget_size_kb"] = pagespeed_budget_size_kb
        if pagespeed_enabled is not UNSET:
            field_dict["pagespeed_enabled"] = pagespeed_enabled
        if pagespeed_excluded_locations is not UNSET:
            field_dict["pagespeed_excluded_locations"] = pagespeed_excluded_locations
        if pagespeed_grade is not UNSET:
            field_dict["pagespeed_grade"] = pagespeed_grade
        if pagespeed_interval is not UNSET:
            field_dict["pagespeed_interval"] = pagespeed_interval
        if pagespeed_results is not UNSET:
            field_dict["pagespeed_results"] = pagespeed_results
        if pagespeed_score is not UNSET:
            field_dict["pagespeed_score"] = pagespeed_score
        if paused_at is not UNSET:
            field_dict["paused_at"] = paused_at
        if paused_reason is not UNSET:
            field_dict["paused_reason"] = paused_reason
        if ping_count is not UNSET:
            field_dict["ping_count"] = ping_count
        if port is not UNSET:
            field_dict["port"] = port
        if project_id is not UNSET:
            field_dict["project_id"] = project_id
        if project_name is not UNSET:
            field_dict["project_name"] = project_name
        if response_assertions is not UNSET:
            field_dict["response_assertions"] = response_assertions
        if response_time is not UNSET:
            field_dict["response_time"] = response_time
        if runbook_url is not UNSET:
            field_dict["runbook_url"] = runbook_url
        if schedule_type is not UNSET:
            field_dict["schedule_type"] = schedule_type
        if security_headers_grade is not UNSET:
            field_dict["security_headers_grade"] = security_headers_grade
        if security_headers_score is not UNSET:
            field_dict["security_headers_score"] = security_headers_score
        if service_id is not UNSET:
            field_dict["service_id"] = service_id
        if ssl_alert_channel_ids is not UNSET:
            field_dict["ssl_alert_channel_ids"] = ssl_alert_channel_ids
        if ssl_alert_days is not UNSET:
            field_dict["ssl_alert_days"] = ssl_alert_days
        if ssl_alert_enabled is not UNSET:
            field_dict["ssl_alert_enabled"] = ssl_alert_enabled
        if ssl_caa_has_record is not UNSET:
            field_dict["ssl_caa_has_record"] = ssl_caa_has_record
        if ssl_caa_records is not UNSET:
            field_dict["ssl_caa_records"] = ssl_caa_records
        if ssl_caa_status is not UNSET:
            field_dict["ssl_caa_status"] = ssl_caa_status
        if ssl_caa_valid is not UNSET:
            field_dict["ssl_caa_valid"] = ssl_caa_valid
        if ssl_chain_error is not UNSET:
            field_dict["ssl_chain_error"] = ssl_chain_error
        if ssl_chain_valid is not UNSET:
            field_dict["ssl_chain_valid"] = ssl_chain_valid
        if ssl_chain_warning is not UNSET:
            field_dict["ssl_chain_warning"] = ssl_chain_warning
        if ssl_cipher_strength is not UNSET:
            field_dict["ssl_cipher_strength"] = ssl_cipher_strength
        if ssl_cipher_suite is not UNSET:
            field_dict["ssl_cipher_suite"] = ssl_cipher_suite
        if ssl_expiry is not UNSET:
            field_dict["ssl_expiry"] = ssl_expiry
        if ssl_hsts_enabled is not UNSET:
            field_dict["ssl_hsts_enabled"] = ssl_hsts_enabled
        if ssl_hsts_max_age is not UNSET:
            field_dict["ssl_hsts_max_age"] = ssl_hsts_max_age
        if ssl_issuer is not UNSET:
            field_dict["ssl_issuer"] = ssl_issuer
        if ssl_tls_version is not UNSET:
            field_dict["ssl_tls_version"] = ssl_tls_version
        if ssl_verify is not UNSET:
            field_dict["ssl_verify"] = ssl_verify
        if timeout is not UNSET:
            field_dict["timeout"] = timeout
        if traceroute_on_timeout is not UNSET:
            field_dict["traceroute_on_timeout"] = traceroute_on_timeout
        if type_ is not UNSET:
            field_dict["type"] = type_
        if url is not UNSET:
            field_dict["url"] = url
        if user_id is not UNSET:
            field_dict["user_id"] = user_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.agent_source_state import AgentSourceState
        from ..models.bot_ua_state_response import BotUaStateResponse
        from ..models.check_response_agent_location_statuses_type_0 import (
            CheckResponseAgentLocationStatusesType0,
        )
        from ..models.check_response_agent_names_type_0 import (
            CheckResponseAgentNamesType0,
        )
        from ..models.check_response_api_scenario_secrets_type_0 import (
            CheckResponseApiScenarioSecretsType0,
        )
        from ..models.check_response_api_scenario_steps_type_0 import (
            CheckResponseApiScenarioStepsType0,
        )
        from ..models.check_response_check_source_critical_type_0 import (
            CheckResponseCheckSourceCriticalType0,
        )
        from ..models.check_response_dns_approved_snapshot_type_0 import (
            CheckResponseDnsApprovedSnapshotType0,
        )
        from ..models.check_response_dns_records_config_type_0 import (
            CheckResponseDnsRecordsConfigType0,
        )
        from ..models.check_response_dns_records_results_type_0 import (
            CheckResponseDnsRecordsResultsType0,
        )
        from ..models.check_response_http_headers_type_0 import (
            CheckResponseHttpHeadersType0,
        )
        from ..models.check_response_mail_results_type_0 import (
            CheckResponseMailResultsType0,
        )
        from ..models.check_response_oidc_config_type_0 import (
            CheckResponseOidcConfigType0,
        )
        from ..models.check_response_oidc_realm_statuses_type_0 import (
            CheckResponseOidcRealmStatusesType0,
        )
        from ..models.check_response_pagespeed_results_type_0 import (
            CheckResponsePagespeedResultsType0,
        )

        d = dict(src_dict)
        created_at = d.pop("created_at")

        id = d.pop("id")

        name = d.pop("name")

        status = CheckStatus(d.pop("status"))

        updated_at = d.pop("updated_at")

        uuid = d.pop("uuid")

        def _parse_agent_location_statuses(
            data: object,
        ) -> CheckResponseAgentLocationStatusesType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                agent_location_statuses_type_0 = (
                    CheckResponseAgentLocationStatusesType0.from_dict(data)
                )

                return agent_location_statuses_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CheckResponseAgentLocationStatusesType0 | None | Unset, data)

        agent_location_statuses = _parse_agent_location_statuses(
            d.pop("agent_location_statuses", UNSET)
        )

        def _parse_agent_names(
            data: object,
        ) -> CheckResponseAgentNamesType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                agent_names_type_0 = CheckResponseAgentNamesType0.from_dict(data)

                return agent_names_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CheckResponseAgentNamesType0 | None | Unset, data)

        agent_names = _parse_agent_names(d.pop("agent_names", UNSET))

        def _parse_agent_sources(data: object) -> list[AgentSourceState] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                agent_sources_type_0 = []
                _agent_sources_type_0 = data
                for agent_sources_type_0_item_data in _agent_sources_type_0:
                    agent_sources_type_0_item = AgentSourceState.from_dict(
                        agent_sources_type_0_item_data
                    )

                    agent_sources_type_0.append(agent_sources_type_0_item)

                return agent_sources_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[AgentSourceState] | None | Unset, data)

        agent_sources = _parse_agent_sources(d.pop("agent_sources", UNSET))

        def _parse_alert_after_failures(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        alert_after_failures = _parse_alert_after_failures(
            d.pop("alert_after_failures", UNSET)
        )

        def _parse_api_scenario_secret_keys(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                api_scenario_secret_keys_type_0 = cast(list[str], data)

                return api_scenario_secret_keys_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        api_scenario_secret_keys = _parse_api_scenario_secret_keys(
            d.pop("api_scenario_secret_keys", UNSET)
        )

        def _parse_api_scenario_secrets(
            data: object,
        ) -> CheckResponseApiScenarioSecretsType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                api_scenario_secrets_type_0 = (
                    CheckResponseApiScenarioSecretsType0.from_dict(data)
                )

                return api_scenario_secrets_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CheckResponseApiScenarioSecretsType0 | None | Unset, data)

        api_scenario_secrets = _parse_api_scenario_secrets(
            d.pop("api_scenario_secrets", UNSET)
        )

        def _parse_api_scenario_steps(
            data: object,
        ) -> CheckResponseApiScenarioStepsType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                api_scenario_steps_type_0 = (
                    CheckResponseApiScenarioStepsType0.from_dict(data)
                )

                return api_scenario_steps_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CheckResponseApiScenarioStepsType0 | None | Unset, data)

        api_scenario_steps = _parse_api_scenario_steps(
            d.pop("api_scenario_steps", UNSET)
        )

        def _parse_assigned_agent_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        assigned_agent_id = _parse_assigned_agent_id(d.pop("assigned_agent_id", UNSET))

        def _parse_assigned_agent_ids(data: object) -> list[int] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                assigned_agent_ids_type_0 = cast(list[int], data)

                return assigned_agent_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int] | None | Unset, data)

        assigned_agent_ids = _parse_assigned_agent_ids(
            d.pop("assigned_agent_ids", UNSET)
        )

        def _parse_assigned_agent_mode(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        assigned_agent_mode = _parse_assigned_agent_mode(
            d.pop("assigned_agent_mode", UNSET)
        )

        def _parse_assigned_agent_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        assigned_agent_name = _parse_assigned_agent_name(
            d.pop("assigned_agent_name", UNSET)
        )

        def _parse_auth_bearer_token(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        auth_bearer_token = _parse_auth_bearer_token(d.pop("auth_bearer_token", UNSET))

        _auth_method = d.pop("auth_method", UNSET)
        auth_method: AuthMethod | Unset
        if isinstance(_auth_method, Unset):
            auth_method = UNSET
        else:
            auth_method = AuthMethod(_auth_method)

        def _parse_auth_password(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        auth_password = _parse_auth_password(d.pop("auth_password", UNSET))

        def _parse_auth_username(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        auth_username = _parse_auth_username(d.pop("auth_username", UNSET))

        def _parse_badge_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        badge_id = _parse_badge_id(d.pop("badge_id", UNSET))

        def _parse_bot_ua_comparison_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        bot_ua_comparison_enabled = _parse_bot_ua_comparison_enabled(
            d.pop("bot_ua_comparison_enabled", UNSET)
        )

        def _parse_bot_ua_interval(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        bot_ua_interval = _parse_bot_ua_interval(d.pop("bot_ua_interval", UNSET))

        def _parse_bot_ua_state(data: object) -> BotUaStateResponse | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                bot_ua_state_type_0 = BotUaStateResponse.from_dict(data)

                return bot_ua_state_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BotUaStateResponse | None | Unset, data)

        bot_ua_state = _parse_bot_ua_state(d.pop("bot_ua_state", UNSET))

        def _parse_check_source_critical(
            data: object,
        ) -> CheckResponseCheckSourceCriticalType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                check_source_critical_type_0 = (
                    CheckResponseCheckSourceCriticalType0.from_dict(data)
                )

                return check_source_critical_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CheckResponseCheckSourceCriticalType0 | None | Unset, data)

        check_source_critical = _parse_check_source_critical(
            d.pop("check_source_critical", UNSET)
        )

        def _parse_content_baseline_empty(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        content_baseline_empty = _parse_content_baseline_empty(
            d.pop("content_baseline_empty", UNSET)
        )

        def _parse_content_change_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        content_change_enabled = _parse_content_change_enabled(
            d.pop("content_change_enabled", UNSET)
        )

        def _parse_content_change_severity(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        content_change_severity = _parse_content_change_severity(
            d.pop("content_change_severity", UNSET)
        )

        def _parse_content_ignore_patterns(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                content_ignore_patterns_type_0 = cast(list[str], data)

                return content_ignore_patterns_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        content_ignore_patterns = _parse_content_ignore_patterns(
            d.pop("content_ignore_patterns", UNSET)
        )

        def _parse_content_match_attribute(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        content_match_attribute = _parse_content_match_attribute(
            d.pop("content_match_attribute", UNSET)
        )

        def _parse_content_match_case_sensitive(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        content_match_case_sensitive = _parse_content_match_case_sensitive(
            d.pop("content_match_case_sensitive", UNSET)
        )

        def _parse_content_match_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        content_match_enabled = _parse_content_match_enabled(
            d.pop("content_match_enabled", UNSET)
        )

        def _parse_content_match_extract(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        content_match_extract = _parse_content_match_extract(
            d.pop("content_match_extract", UNSET)
        )

        def _parse_content_match_selector(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        content_match_selector = _parse_content_match_selector(
            d.pop("content_match_selector", UNSET)
        )

        def _parse_content_match_text(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        content_match_text = _parse_content_match_text(
            d.pop("content_match_text", UNSET)
        )

        def _parse_content_match_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        content_match_type = _parse_content_match_type(
            d.pop("content_match_type", UNSET)
        )

        def _parse_content_unstable(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        content_unstable = _parse_content_unstable(d.pop("content_unstable", UNSET))

        def _parse_cron_expression(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cron_expression = _parse_cron_expression(d.pop("cron_expression", UNSET))

        def _parse_cron_timezone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cron_timezone = _parse_cron_timezone(d.pop("cron_timezone", UNSET))

        def _parse_current_run_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        current_run_id = _parse_current_run_id(d.pop("current_run_id", UNSET))

        def _parse_db_expected_result(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        db_expected_result = _parse_db_expected_result(
            d.pop("db_expected_result", UNSET)
        )

        def _parse_db_host(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        db_host = _parse_db_host(d.pop("db_host", UNSET))

        def _parse_db_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        db_name = _parse_db_name(d.pop("db_name", UNSET))

        def _parse_db_password(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        db_password = _parse_db_password(d.pop("db_password", UNSET))

        def _parse_db_port(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        db_port = _parse_db_port(d.pop("db_port", UNSET))

        def _parse_db_query(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        db_query = _parse_db_query(d.pop("db_query", UNSET))

        def _parse_db_ssl_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        db_ssl_enabled = _parse_db_ssl_enabled(d.pop("db_ssl_enabled", UNSET))

        def _parse_db_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        db_type = _parse_db_type(d.pop("db_type", UNSET))

        def _parse_db_username(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        db_username = _parse_db_username(d.pop("db_username", UNSET))

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_dns_approved_snapshot(
            data: object,
        ) -> CheckResponseDnsApprovedSnapshotType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                dns_approved_snapshot_type_0 = (
                    CheckResponseDnsApprovedSnapshotType0.from_dict(data)
                )

                return dns_approved_snapshot_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CheckResponseDnsApprovedSnapshotType0 | None | Unset, data)

        dns_approved_snapshot = _parse_dns_approved_snapshot(
            d.pop("dns_approved_snapshot", UNSET)
        )

        def _parse_dns_change_alert_channel_ids(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        dns_change_alert_channel_ids = _parse_dns_change_alert_channel_ids(
            d.pop("dns_change_alert_channel_ids", UNSET)
        )

        def _parse_dns_change_detection_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        dns_change_detection_enabled = _parse_dns_change_detection_enabled(
            d.pop("dns_change_detection_enabled", UNSET)
        )

        def _parse_dns_dkim_record(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        dns_dkim_record = _parse_dns_dkim_record(d.pop("dns_dkim_record", UNSET))

        def _parse_dns_dkim_selector(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        dns_dkim_selector = _parse_dns_dkim_selector(d.pop("dns_dkim_selector", UNSET))

        def _parse_dns_dkim_valid(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        dns_dkim_valid = _parse_dns_dkim_valid(d.pop("dns_dkim_valid", UNSET))

        def _parse_dns_dmarc_policy(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        dns_dmarc_policy = _parse_dns_dmarc_policy(d.pop("dns_dmarc_policy", UNSET))

        def _parse_dns_dmarc_record(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        dns_dmarc_record = _parse_dns_dmarc_record(d.pop("dns_dmarc_record", UNSET))

        def _parse_dns_dnssec_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        dns_dnssec_enabled = _parse_dns_dnssec_enabled(
            d.pop("dns_dnssec_enabled", UNSET)
        )

        def _parse_dns_expected_ips(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                dns_expected_ips_type_0 = cast(list[str], data)

                return dns_expected_ips_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        dns_expected_ips = _parse_dns_expected_ips(d.pop("dns_expected_ips", UNSET))

        def _parse_dns_expected_value(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        dns_expected_value = _parse_dns_expected_value(
            d.pop("dns_expected_value", UNSET)
        )

        def _parse_dns_hijack_alert_channel_ids(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        dns_hijack_alert_channel_ids = _parse_dns_hijack_alert_channel_ids(
            d.pop("dns_hijack_alert_channel_ids", UNSET)
        )

        def _parse_dns_hijack_alert_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        dns_hijack_alert_enabled = _parse_dns_hijack_alert_enabled(
            d.pop("dns_hijack_alert_enabled", UNSET)
        )

        def _parse_dns_multi_record_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        dns_multi_record_enabled = _parse_dns_multi_record_enabled(
            d.pop("dns_multi_record_enabled", UNSET)
        )

        def _parse_dns_record_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        dns_record_type = _parse_dns_record_type(d.pop("dns_record_type", UNSET))

        def _parse_dns_records_config(
            data: object,
        ) -> CheckResponseDnsRecordsConfigType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                dns_records_config_type_0 = (
                    CheckResponseDnsRecordsConfigType0.from_dict(data)
                )

                return dns_records_config_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CheckResponseDnsRecordsConfigType0 | None | Unset, data)

        dns_records_config = _parse_dns_records_config(
            d.pop("dns_records_config", UNSET)
        )

        def _parse_dns_records_results(
            data: object,
        ) -> CheckResponseDnsRecordsResultsType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                dns_records_results_type_0 = (
                    CheckResponseDnsRecordsResultsType0.from_dict(data)
                )

                return dns_records_results_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CheckResponseDnsRecordsResultsType0 | None | Unset, data)

        dns_records_results = _parse_dns_records_results(
            d.pop("dns_records_results", UNSET)
        )

        def _parse_dns_server(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        dns_server = _parse_dns_server(d.pop("dns_server", UNSET))

        def _parse_dns_soa_alert_on_change(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        dns_soa_alert_on_change = _parse_dns_soa_alert_on_change(
            d.pop("dns_soa_alert_on_change", UNSET)
        )

        def _parse_dns_soa_expire(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        dns_soa_expire = _parse_dns_soa_expire(d.pop("dns_soa_expire", UNSET))

        def _parse_dns_soa_primary_ns(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        dns_soa_primary_ns = _parse_dns_soa_primary_ns(
            d.pop("dns_soa_primary_ns", UNSET)
        )

        def _parse_dns_soa_refresh(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        dns_soa_refresh = _parse_dns_soa_refresh(d.pop("dns_soa_refresh", UNSET))

        def _parse_dns_soa_retry(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        dns_soa_retry = _parse_dns_soa_retry(d.pop("dns_soa_retry", UNSET))

        def _parse_dns_soa_serial(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        dns_soa_serial = _parse_dns_soa_serial(d.pop("dns_soa_serial", UNSET))

        def _parse_dns_spf_record(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        dns_spf_record = _parse_dns_spf_record(d.pop("dns_spf_record", UNSET))

        def _parse_dns_spf_valid(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        dns_spf_valid = _parse_dns_spf_valid(d.pop("dns_spf_valid", UNSET))

        def _parse_dns_txt_monitoring_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        dns_txt_monitoring_enabled = _parse_dns_txt_monitoring_enabled(
            d.pop("dns_txt_monitoring_enabled", UNSET)
        )

        def _parse_domain_alert_channel_ids(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        domain_alert_channel_ids = _parse_domain_alert_channel_ids(
            d.pop("domain_alert_channel_ids", UNSET)
        )

        def _parse_domain_alert_days(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        domain_alert_days = _parse_domain_alert_days(d.pop("domain_alert_days", UNSET))

        def _parse_domain_alert_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        domain_alert_enabled = _parse_domain_alert_enabled(
            d.pop("domain_alert_enabled", UNSET)
        )

        def _parse_domain_expiry(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        domain_expiry = _parse_domain_expiry(d.pop("domain_expiry", UNSET))

        def _parse_domain_registrar(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        domain_registrar = _parse_domain_registrar(d.pop("domain_registrar", UNSET))

        def _parse_effective_interval(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        effective_interval = _parse_effective_interval(
            d.pop("effective_interval", UNSET)
        )

        def _parse_escalation_policy_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        escalation_policy_id = _parse_escalation_policy_id(
            d.pop("escalation_policy_id", UNSET)
        )

        def _parse_escalation_policy_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        escalation_policy_name = _parse_escalation_policy_name(
            d.pop("escalation_policy_name", UNSET)
        )

        expected_status_codes = cast(list[int], d.pop("expected_status_codes", UNSET))

        def _parse_flap_detection_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        flap_detection_enabled = _parse_flap_detection_enabled(
            d.pop("flap_detection_enabled", UNSET)
        )

        def _parse_flap_threshold(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        flap_threshold = _parse_flap_threshold(d.pop("flap_threshold", UNSET))

        def _parse_flap_window_minutes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        flap_window_minutes = _parse_flap_window_minutes(
            d.pop("flap_window_minutes", UNSET)
        )

        def _parse_ftp_passive(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        ftp_passive = _parse_ftp_passive(d.pop("ftp_passive", UNSET))

        def _parse_ftp_password(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ftp_password = _parse_ftp_password(d.pop("ftp_password", UNSET))

        def _parse_ftp_path(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ftp_path = _parse_ftp_path(d.pop("ftp_path", UNSET))

        def _parse_ftp_protocol(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ftp_protocol = _parse_ftp_protocol(d.pop("ftp_protocol", UNSET))

        def _parse_ftp_username(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ftp_username = _parse_ftp_username(d.pop("ftp_username", UNSET))

        def _parse_geo_content_consistency_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        geo_content_consistency_enabled = _parse_geo_content_consistency_enabled(
            d.pop("geo_content_consistency_enabled", UNSET)
        )

        def _parse_geo_excluded_locations(data: object) -> list[int] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                geo_excluded_locations_type_0 = cast(list[int], data)

                return geo_excluded_locations_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int] | None | Unset, data)

        geo_excluded_locations = _parse_geo_excluded_locations(
            d.pop("geo_excluded_locations", UNSET)
        )

        def _parse_geo_monitoring_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        geo_monitoring_enabled = _parse_geo_monitoring_enabled(
            d.pop("geo_monitoring_enabled", UNSET)
        )

        grace_period = d.pop("grace_period", UNSET)

        def _parse_host(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        host = _parse_host(d.pop("host", UNSET))

        def _parse_http_body(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        http_body = _parse_http_body(d.pop("http_body", UNSET))

        def _parse_http_body_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        http_body_type = _parse_http_body_type(d.pop("http_body_type", UNSET))

        def _parse_http_follow_redirects(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        http_follow_redirects = _parse_http_follow_redirects(
            d.pop("http_follow_redirects", UNSET)
        )

        def _parse_http_form_check_after_login_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        http_form_check_after_login_url = _parse_http_form_check_after_login_url(
            d.pop("http_form_check_after_login_url", UNSET)
        )

        def _parse_http_form_login_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        http_form_login_enabled = _parse_http_form_login_enabled(
            d.pop("http_form_login_enabled", UNSET)
        )

        def _parse_http_form_login_success_text(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        http_form_login_success_text = _parse_http_form_login_success_text(
            d.pop("http_form_login_success_text", UNSET)
        )

        def _parse_http_form_login_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        http_form_login_url = _parse_http_form_login_url(
            d.pop("http_form_login_url", UNSET)
        )

        def _parse_http_headers(
            data: object,
        ) -> CheckResponseHttpHeadersType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                http_headers_type_0 = CheckResponseHttpHeadersType0.from_dict(data)

                return http_headers_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CheckResponseHttpHeadersType0 | None | Unset, data)

        http_headers = _parse_http_headers(d.pop("http_headers", UNSET))

        def _parse_http_method(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        http_method = _parse_http_method(d.pop("http_method", UNSET))

        interval = d.pop("interval", UNSET)

        interval_clamped = d.pop("interval_clamped", UNSET)

        is_active = d.pop("is_active", UNSET)

        def _parse_last_duration(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        last_duration = _parse_last_duration(d.pop("last_duration", UNSET))

        def _parse_last_ping(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        last_ping = _parse_last_ping(d.pop("last_ping", UNSET))

        def _parse_last_ping_ip(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        last_ping_ip = _parse_last_ping_ip(d.pop("last_ping_ip", UNSET))

        def _parse_last_ping_user_agent(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        last_ping_user_agent = _parse_last_ping_user_agent(
            d.pop("last_ping_user_agent", UNSET)
        )

        def _parse_last_start(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        last_start = _parse_last_start(d.pop("last_start", UNSET))

        def _parse_mail_blacklist_servers(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mail_blacklist_servers = _parse_mail_blacklist_servers(
            d.pop("mail_blacklist_servers", UNSET)
        )

        def _parse_mail_check_blacklist(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        mail_check_blacklist = _parse_mail_check_blacklist(
            d.pop("mail_check_blacklist", UNSET)
        )

        def _parse_mail_check_dkim(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        mail_check_dkim = _parse_mail_check_dkim(d.pop("mail_check_dkim", UNSET))

        def _parse_mail_check_dmarc(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        mail_check_dmarc = _parse_mail_check_dmarc(d.pop("mail_check_dmarc", UNSET))

        def _parse_mail_check_ptr(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        mail_check_ptr = _parse_mail_check_ptr(d.pop("mail_check_ptr", UNSET))

        def _parse_mail_check_spf(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        mail_check_spf = _parse_mail_check_spf(d.pop("mail_check_spf", UNSET))

        def _parse_mail_dkim_selectors(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mail_dkim_selectors = _parse_mail_dkim_selectors(
            d.pop("mail_dkim_selectors", UNSET)
        )

        def _parse_mail_domain(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mail_domain = _parse_mail_domain(d.pop("mail_domain", UNSET))

        def _parse_mail_grade(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mail_grade = _parse_mail_grade(d.pop("mail_grade", UNSET))

        def _parse_mail_imap_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        mail_imap_enabled = _parse_mail_imap_enabled(d.pop("mail_imap_enabled", UNSET))

        def _parse_mail_imap_port(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        mail_imap_port = _parse_mail_imap_port(d.pop("mail_imap_port", UNSET))

        def _parse_mail_imap_ssl(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        mail_imap_ssl = _parse_mail_imap_ssl(d.pop("mail_imap_ssl", UNSET))

        def _parse_mail_pop3_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        mail_pop3_enabled = _parse_mail_pop3_enabled(d.pop("mail_pop3_enabled", UNSET))

        def _parse_mail_pop3_port(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        mail_pop3_port = _parse_mail_pop3_port(d.pop("mail_pop3_port", UNSET))

        def _parse_mail_pop3_ssl(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        mail_pop3_ssl = _parse_mail_pop3_ssl(d.pop("mail_pop3_ssl", UNSET))

        def _parse_mail_results(
            data: object,
        ) -> CheckResponseMailResultsType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                mail_results_type_0 = CheckResponseMailResultsType0.from_dict(data)

                return mail_results_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CheckResponseMailResultsType0 | None | Unset, data)

        mail_results = _parse_mail_results(d.pop("mail_results", UNSET))

        def _parse_mail_score(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        mail_score = _parse_mail_score(d.pop("mail_score", UNSET))

        def _parse_mail_smtp_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        mail_smtp_enabled = _parse_mail_smtp_enabled(d.pop("mail_smtp_enabled", UNSET))

        def _parse_mail_smtp_open_relay(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        mail_smtp_open_relay = _parse_mail_smtp_open_relay(
            d.pop("mail_smtp_open_relay", UNSET)
        )

        def _parse_mail_smtp_port(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        mail_smtp_port = _parse_mail_smtp_port(d.pop("mail_smtp_port", UNSET))

        def _parse_mail_smtp_starttls(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        mail_smtp_starttls = _parse_mail_smtp_starttls(
            d.pop("mail_smtp_starttls", UNSET)
        )

        no_fresh_data = d.pop("no_fresh_data", UNSET)

        def _parse_oidc_config(
            data: object,
        ) -> CheckResponseOidcConfigType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                oidc_config_type_0 = CheckResponseOidcConfigType0.from_dict(data)

                return oidc_config_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CheckResponseOidcConfigType0 | None | Unset, data)

        oidc_config = _parse_oidc_config(d.pop("oidc_config", UNSET))

        def _parse_oidc_realm_statuses(
            data: object,
        ) -> CheckResponseOidcRealmStatusesType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                oidc_realm_statuses_type_0 = (
                    CheckResponseOidcRealmStatusesType0.from_dict(data)
                )

                return oidc_realm_statuses_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CheckResponseOidcRealmStatusesType0 | None | Unset, data)

        oidc_realm_statuses = _parse_oidc_realm_statuses(
            d.pop("oidc_realm_statuses", UNSET)
        )

        def _parse_organization_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        organization_id = _parse_organization_id(d.pop("organization_id", UNSET))

        def _parse_organization_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        organization_name = _parse_organization_name(d.pop("organization_name", UNSET))

        def _parse_owner_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        owner_email = _parse_owner_email(d.pop("owner_email", UNSET))

        def _parse_pagespeed_budget_load_ms(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        pagespeed_budget_load_ms = _parse_pagespeed_budget_load_ms(
            d.pop("pagespeed_budget_load_ms", UNSET)
        )

        def _parse_pagespeed_budget_score(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        pagespeed_budget_score = _parse_pagespeed_budget_score(
            d.pop("pagespeed_budget_score", UNSET)
        )

        def _parse_pagespeed_budget_size_kb(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        pagespeed_budget_size_kb = _parse_pagespeed_budget_size_kb(
            d.pop("pagespeed_budget_size_kb", UNSET)
        )

        def _parse_pagespeed_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        pagespeed_enabled = _parse_pagespeed_enabled(d.pop("pagespeed_enabled", UNSET))

        def _parse_pagespeed_excluded_locations(
            data: object,
        ) -> list[int] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                pagespeed_excluded_locations_type_0 = cast(list[int], data)

                return pagespeed_excluded_locations_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int] | None | Unset, data)

        pagespeed_excluded_locations = _parse_pagespeed_excluded_locations(
            d.pop("pagespeed_excluded_locations", UNSET)
        )

        def _parse_pagespeed_grade(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pagespeed_grade = _parse_pagespeed_grade(d.pop("pagespeed_grade", UNSET))

        def _parse_pagespeed_interval(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        pagespeed_interval = _parse_pagespeed_interval(
            d.pop("pagespeed_interval", UNSET)
        )

        def _parse_pagespeed_results(
            data: object,
        ) -> CheckResponsePagespeedResultsType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                pagespeed_results_type_0 = CheckResponsePagespeedResultsType0.from_dict(
                    data
                )

                return pagespeed_results_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CheckResponsePagespeedResultsType0 | None | Unset, data)

        pagespeed_results = _parse_pagespeed_results(d.pop("pagespeed_results", UNSET))

        def _parse_pagespeed_score(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        pagespeed_score = _parse_pagespeed_score(d.pop("pagespeed_score", UNSET))

        def _parse_paused_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        paused_at = _parse_paused_at(d.pop("paused_at", UNSET))

        def _parse_paused_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        paused_reason = _parse_paused_reason(d.pop("paused_reason", UNSET))

        def _parse_ping_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        ping_count = _parse_ping_count(d.pop("ping_count", UNSET))

        def _parse_port(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        port = _parse_port(d.pop("port", UNSET))

        def _parse_project_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        project_id = _parse_project_id(d.pop("project_id", UNSET))

        def _parse_project_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        project_name = _parse_project_name(d.pop("project_name", UNSET))

        def _parse_response_assertions(data: object) -> list[Any] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                response_assertions_type_0 = cast(list[Any], data)

                return response_assertions_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[Any] | None | Unset, data)

        response_assertions = _parse_response_assertions(
            d.pop("response_assertions", UNSET)
        )

        def _parse_response_time(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        response_time = _parse_response_time(d.pop("response_time", UNSET))

        def _parse_runbook_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        runbook_url = _parse_runbook_url(d.pop("runbook_url", UNSET))

        _schedule_type = d.pop("schedule_type", UNSET)
        schedule_type: ScheduleType | Unset
        if isinstance(_schedule_type, Unset):
            schedule_type = UNSET
        else:
            schedule_type = ScheduleType(_schedule_type)

        def _parse_security_headers_grade(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        security_headers_grade = _parse_security_headers_grade(
            d.pop("security_headers_grade", UNSET)
        )

        def _parse_security_headers_score(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        security_headers_score = _parse_security_headers_score(
            d.pop("security_headers_score", UNSET)
        )

        def _parse_service_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        service_id = _parse_service_id(d.pop("service_id", UNSET))

        def _parse_ssl_alert_channel_ids(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ssl_alert_channel_ids = _parse_ssl_alert_channel_ids(
            d.pop("ssl_alert_channel_ids", UNSET)
        )

        def _parse_ssl_alert_days(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ssl_alert_days = _parse_ssl_alert_days(d.pop("ssl_alert_days", UNSET))

        def _parse_ssl_alert_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        ssl_alert_enabled = _parse_ssl_alert_enabled(d.pop("ssl_alert_enabled", UNSET))

        def _parse_ssl_caa_has_record(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        ssl_caa_has_record = _parse_ssl_caa_has_record(
            d.pop("ssl_caa_has_record", UNSET)
        )

        def _parse_ssl_caa_records(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ssl_caa_records = _parse_ssl_caa_records(d.pop("ssl_caa_records", UNSET))

        def _parse_ssl_caa_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ssl_caa_status = _parse_ssl_caa_status(d.pop("ssl_caa_status", UNSET))

        def _parse_ssl_caa_valid(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        ssl_caa_valid = _parse_ssl_caa_valid(d.pop("ssl_caa_valid", UNSET))

        def _parse_ssl_chain_error(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ssl_chain_error = _parse_ssl_chain_error(d.pop("ssl_chain_error", UNSET))

        def _parse_ssl_chain_valid(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        ssl_chain_valid = _parse_ssl_chain_valid(d.pop("ssl_chain_valid", UNSET))

        def _parse_ssl_chain_warning(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ssl_chain_warning = _parse_ssl_chain_warning(d.pop("ssl_chain_warning", UNSET))

        def _parse_ssl_cipher_strength(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        ssl_cipher_strength = _parse_ssl_cipher_strength(
            d.pop("ssl_cipher_strength", UNSET)
        )

        def _parse_ssl_cipher_suite(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ssl_cipher_suite = _parse_ssl_cipher_suite(d.pop("ssl_cipher_suite", UNSET))

        def _parse_ssl_expiry(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ssl_expiry = _parse_ssl_expiry(d.pop("ssl_expiry", UNSET))

        def _parse_ssl_hsts_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        ssl_hsts_enabled = _parse_ssl_hsts_enabled(d.pop("ssl_hsts_enabled", UNSET))

        def _parse_ssl_hsts_max_age(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        ssl_hsts_max_age = _parse_ssl_hsts_max_age(d.pop("ssl_hsts_max_age", UNSET))

        def _parse_ssl_issuer(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ssl_issuer = _parse_ssl_issuer(d.pop("ssl_issuer", UNSET))

        def _parse_ssl_tls_version(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ssl_tls_version = _parse_ssl_tls_version(d.pop("ssl_tls_version", UNSET))

        def _parse_ssl_verify(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        ssl_verify = _parse_ssl_verify(d.pop("ssl_verify", UNSET))

        def _parse_timeout(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        timeout = _parse_timeout(d.pop("timeout", UNSET))

        def _parse_traceroute_on_timeout(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        traceroute_on_timeout = _parse_traceroute_on_timeout(
            d.pop("traceroute_on_timeout", UNSET)
        )

        type_ = d.pop("type", UNSET)

        def _parse_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        url = _parse_url(d.pop("url", UNSET))

        def _parse_user_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        user_id = _parse_user_id(d.pop("user_id", UNSET))

        check_response = cls(
            created_at=created_at,
            id=id,
            name=name,
            status=status,
            updated_at=updated_at,
            uuid=uuid,
            agent_location_statuses=agent_location_statuses,
            agent_names=agent_names,
            agent_sources=agent_sources,
            alert_after_failures=alert_after_failures,
            api_scenario_secret_keys=api_scenario_secret_keys,
            api_scenario_secrets=api_scenario_secrets,
            api_scenario_steps=api_scenario_steps,
            assigned_agent_id=assigned_agent_id,
            assigned_agent_ids=assigned_agent_ids,
            assigned_agent_mode=assigned_agent_mode,
            assigned_agent_name=assigned_agent_name,
            auth_bearer_token=auth_bearer_token,
            auth_method=auth_method,
            auth_password=auth_password,
            auth_username=auth_username,
            badge_id=badge_id,
            bot_ua_comparison_enabled=bot_ua_comparison_enabled,
            bot_ua_interval=bot_ua_interval,
            bot_ua_state=bot_ua_state,
            check_source_critical=check_source_critical,
            content_baseline_empty=content_baseline_empty,
            content_change_enabled=content_change_enabled,
            content_change_severity=content_change_severity,
            content_ignore_patterns=content_ignore_patterns,
            content_match_attribute=content_match_attribute,
            content_match_case_sensitive=content_match_case_sensitive,
            content_match_enabled=content_match_enabled,
            content_match_extract=content_match_extract,
            content_match_selector=content_match_selector,
            content_match_text=content_match_text,
            content_match_type=content_match_type,
            content_unstable=content_unstable,
            cron_expression=cron_expression,
            cron_timezone=cron_timezone,
            current_run_id=current_run_id,
            db_expected_result=db_expected_result,
            db_host=db_host,
            db_name=db_name,
            db_password=db_password,
            db_port=db_port,
            db_query=db_query,
            db_ssl_enabled=db_ssl_enabled,
            db_type=db_type,
            db_username=db_username,
            description=description,
            dns_approved_snapshot=dns_approved_snapshot,
            dns_change_alert_channel_ids=dns_change_alert_channel_ids,
            dns_change_detection_enabled=dns_change_detection_enabled,
            dns_dkim_record=dns_dkim_record,
            dns_dkim_selector=dns_dkim_selector,
            dns_dkim_valid=dns_dkim_valid,
            dns_dmarc_policy=dns_dmarc_policy,
            dns_dmarc_record=dns_dmarc_record,
            dns_dnssec_enabled=dns_dnssec_enabled,
            dns_expected_ips=dns_expected_ips,
            dns_expected_value=dns_expected_value,
            dns_hijack_alert_channel_ids=dns_hijack_alert_channel_ids,
            dns_hijack_alert_enabled=dns_hijack_alert_enabled,
            dns_multi_record_enabled=dns_multi_record_enabled,
            dns_record_type=dns_record_type,
            dns_records_config=dns_records_config,
            dns_records_results=dns_records_results,
            dns_server=dns_server,
            dns_soa_alert_on_change=dns_soa_alert_on_change,
            dns_soa_expire=dns_soa_expire,
            dns_soa_primary_ns=dns_soa_primary_ns,
            dns_soa_refresh=dns_soa_refresh,
            dns_soa_retry=dns_soa_retry,
            dns_soa_serial=dns_soa_serial,
            dns_spf_record=dns_spf_record,
            dns_spf_valid=dns_spf_valid,
            dns_txt_monitoring_enabled=dns_txt_monitoring_enabled,
            domain_alert_channel_ids=domain_alert_channel_ids,
            domain_alert_days=domain_alert_days,
            domain_alert_enabled=domain_alert_enabled,
            domain_expiry=domain_expiry,
            domain_registrar=domain_registrar,
            effective_interval=effective_interval,
            escalation_policy_id=escalation_policy_id,
            escalation_policy_name=escalation_policy_name,
            expected_status_codes=expected_status_codes,
            flap_detection_enabled=flap_detection_enabled,
            flap_threshold=flap_threshold,
            flap_window_minutes=flap_window_minutes,
            ftp_passive=ftp_passive,
            ftp_password=ftp_password,
            ftp_path=ftp_path,
            ftp_protocol=ftp_protocol,
            ftp_username=ftp_username,
            geo_content_consistency_enabled=geo_content_consistency_enabled,
            geo_excluded_locations=geo_excluded_locations,
            geo_monitoring_enabled=geo_monitoring_enabled,
            grace_period=grace_period,
            host=host,
            http_body=http_body,
            http_body_type=http_body_type,
            http_follow_redirects=http_follow_redirects,
            http_form_check_after_login_url=http_form_check_after_login_url,
            http_form_login_enabled=http_form_login_enabled,
            http_form_login_success_text=http_form_login_success_text,
            http_form_login_url=http_form_login_url,
            http_headers=http_headers,
            http_method=http_method,
            interval=interval,
            interval_clamped=interval_clamped,
            is_active=is_active,
            last_duration=last_duration,
            last_ping=last_ping,
            last_ping_ip=last_ping_ip,
            last_ping_user_agent=last_ping_user_agent,
            last_start=last_start,
            mail_blacklist_servers=mail_blacklist_servers,
            mail_check_blacklist=mail_check_blacklist,
            mail_check_dkim=mail_check_dkim,
            mail_check_dmarc=mail_check_dmarc,
            mail_check_ptr=mail_check_ptr,
            mail_check_spf=mail_check_spf,
            mail_dkim_selectors=mail_dkim_selectors,
            mail_domain=mail_domain,
            mail_grade=mail_grade,
            mail_imap_enabled=mail_imap_enabled,
            mail_imap_port=mail_imap_port,
            mail_imap_ssl=mail_imap_ssl,
            mail_pop3_enabled=mail_pop3_enabled,
            mail_pop3_port=mail_pop3_port,
            mail_pop3_ssl=mail_pop3_ssl,
            mail_results=mail_results,
            mail_score=mail_score,
            mail_smtp_enabled=mail_smtp_enabled,
            mail_smtp_open_relay=mail_smtp_open_relay,
            mail_smtp_port=mail_smtp_port,
            mail_smtp_starttls=mail_smtp_starttls,
            no_fresh_data=no_fresh_data,
            oidc_config=oidc_config,
            oidc_realm_statuses=oidc_realm_statuses,
            organization_id=organization_id,
            organization_name=organization_name,
            owner_email=owner_email,
            pagespeed_budget_load_ms=pagespeed_budget_load_ms,
            pagespeed_budget_score=pagespeed_budget_score,
            pagespeed_budget_size_kb=pagespeed_budget_size_kb,
            pagespeed_enabled=pagespeed_enabled,
            pagespeed_excluded_locations=pagespeed_excluded_locations,
            pagespeed_grade=pagespeed_grade,
            pagespeed_interval=pagespeed_interval,
            pagespeed_results=pagespeed_results,
            pagespeed_score=pagespeed_score,
            paused_at=paused_at,
            paused_reason=paused_reason,
            ping_count=ping_count,
            port=port,
            project_id=project_id,
            project_name=project_name,
            response_assertions=response_assertions,
            response_time=response_time,
            runbook_url=runbook_url,
            schedule_type=schedule_type,
            security_headers_grade=security_headers_grade,
            security_headers_score=security_headers_score,
            service_id=service_id,
            ssl_alert_channel_ids=ssl_alert_channel_ids,
            ssl_alert_days=ssl_alert_days,
            ssl_alert_enabled=ssl_alert_enabled,
            ssl_caa_has_record=ssl_caa_has_record,
            ssl_caa_records=ssl_caa_records,
            ssl_caa_status=ssl_caa_status,
            ssl_caa_valid=ssl_caa_valid,
            ssl_chain_error=ssl_chain_error,
            ssl_chain_valid=ssl_chain_valid,
            ssl_chain_warning=ssl_chain_warning,
            ssl_cipher_strength=ssl_cipher_strength,
            ssl_cipher_suite=ssl_cipher_suite,
            ssl_expiry=ssl_expiry,
            ssl_hsts_enabled=ssl_hsts_enabled,
            ssl_hsts_max_age=ssl_hsts_max_age,
            ssl_issuer=ssl_issuer,
            ssl_tls_version=ssl_tls_version,
            ssl_verify=ssl_verify,
            timeout=timeout,
            traceroute_on_timeout=traceroute_on_timeout,
            type_=type_,
            url=url,
            user_id=user_id,
        )

        check_response.additional_properties = d
        return check_response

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
