from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.auth_method import AuthMethod
from ..models.schedule_type import ScheduleType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.check_update_api_scenario_secrets_type_0 import (
        CheckUpdateApiScenarioSecretsType0,
    )
    from ..models.check_update_api_scenario_steps_type_0 import (
        CheckUpdateApiScenarioStepsType0,
    )
    from ..models.check_update_check_source_critical_type_0 import (
        CheckUpdateCheckSourceCriticalType0,
    )
    from ..models.check_update_dns_records_config_type_0 import (
        CheckUpdateDnsRecordsConfigType0,
    )
    from ..models.check_update_http_form_login_data_type_0 import (
        CheckUpdateHttpFormLoginDataType0,
    )
    from ..models.check_update_http_headers_type_0 import CheckUpdateHttpHeadersType0
    from ..models.check_update_oidc_config_type_0 import CheckUpdateOidcConfigType0


T = TypeVar("T", bound="CheckUpdate")


@_attrs_define
class CheckUpdate:
    """
    Attributes:
        alert_after_failures (int | None | Unset):
        api_scenario_secrets (CheckUpdateApiScenarioSecretsType0 | None | Unset):
        api_scenario_steps (CheckUpdateApiScenarioStepsType0 | None | Unset):
        assigned_agent_id (int | None | Unset):
        assigned_agent_ids (list[int] | None | Unset):
        auth_bearer_token (None | str | Unset):
        auth_method (AuthMethod | None | Unset):
        auth_password (None | str | Unset):
        auth_username (None | str | Unset):
        bot_ua_comparison_enabled (bool | None | Unset):
        bot_ua_interval (int | None | Unset):
        check_source_critical (CheckUpdateCheckSourceCriticalType0 | None | Unset):
        content_change_enabled (bool | None | Unset):
        content_change_severity (None | str | Unset):
        content_ignore_patterns (list[str] | None | Unset):
        content_match_attribute (None | str | Unset):
        content_match_case_sensitive (bool | None | Unset):
        content_match_enabled (bool | None | Unset):
        content_match_extract (None | str | Unset):
        content_match_selector (None | str | Unset):
        content_match_text (None | str | Unset):
        content_match_type (None | str | Unset):
        cron_expression (None | str | Unset):
        cron_timezone (None | str | Unset):
        db_expected_result (None | str | Unset):
        db_host (None | str | Unset):
        db_name (None | str | Unset):
        db_password (None | str | Unset):
        db_port (int | None | Unset):
        db_query (None | str | Unset):
        db_ssl_enabled (bool | None | Unset):
        db_type (None | str | Unset):
        db_username (None | str | Unset):
        description (None | str | Unset):
        dns_change_alert_channel_ids (None | str | Unset):
        dns_change_detection_enabled (bool | None | Unset):
        dns_dkim_selector (None | str | Unset):
        dns_dnssec_enabled (bool | None | Unset):
        dns_expected_ips (list[str] | None | Unset):
        dns_expected_value (None | str | Unset):
        dns_hijack_alert_channel_ids (None | str | Unset):
        dns_hijack_alert_enabled (bool | None | Unset):
        dns_multi_record_enabled (bool | None | Unset):
        dns_record_type (None | str | Unset):
        dns_records_config (CheckUpdateDnsRecordsConfigType0 | None | Unset):
        dns_server (None | str | Unset):
        dns_soa_alert_on_change (bool | None | Unset):
        dns_txt_monitoring_enabled (bool | None | Unset):
        escalation_policy_id (int | None | Unset):
        expected_status_codes (list[int] | None | Unset):
        flap_detection_enabled (bool | None | Unset):
        flap_threshold (int | None | Unset):
        flap_window_minutes (int | None | Unset):
        ftp_passive (bool | None | Unset):
        ftp_password (None | str | Unset):
        ftp_path (None | str | Unset):
        ftp_protocol (None | str | Unset):
        ftp_username (None | str | Unset):
        geo_content_consistency_enabled (bool | None | Unset):
        geo_excluded_locations (list[int] | None | Unset):
        geo_monitoring_enabled (bool | None | Unset):
        grace_period (int | None | Unset):
        host (None | str | Unset):
        http_body (None | str | Unset):
        http_body_type (None | str | Unset):
        http_follow_redirects (bool | None | Unset):
        http_form_check_after_login_url (None | str | Unset):
        http_form_login_data (CheckUpdateHttpFormLoginDataType0 | None | Unset):
        http_form_login_enabled (bool | None | Unset):
        http_form_login_success_text (None | str | Unset):
        http_form_login_url (None | str | Unset):
        http_headers (CheckUpdateHttpHeadersType0 | None | Unset): Complete header set. For a stored name, null, '' or
            '********' keeps the stored value; names left out are removed; {} removes all.
        http_method (None | str | Unset):
        interval (int | None | Unset):
        is_active (bool | None | Unset):
        mail_blacklist_servers (None | str | Unset):
        mail_check_blacklist (bool | None | Unset):
        mail_check_dkim (bool | None | Unset):
        mail_check_dmarc (bool | None | Unset):
        mail_check_ptr (bool | None | Unset):
        mail_check_spf (bool | None | Unset):
        mail_dkim_selectors (None | str | Unset):
        mail_domain (None | str | Unset):
        mail_imap_enabled (bool | None | Unset):
        mail_imap_port (int | None | Unset):
        mail_imap_ssl (bool | None | Unset):
        mail_pop3_enabled (bool | None | Unset):
        mail_pop3_port (int | None | Unset):
        mail_pop3_ssl (bool | None | Unset):
        mail_smtp_enabled (bool | None | Unset):
        mail_smtp_open_relay (bool | None | Unset):
        mail_smtp_port (int | None | Unset):
        mail_smtp_starttls (bool | None | Unset):
        name (None | str | Unset):
        oidc_config (CheckUpdateOidcConfigType0 | None | Unset):
        pagespeed_budget_load_ms (int | None | Unset):
        pagespeed_budget_score (int | None | Unset):
        pagespeed_budget_size_kb (int | None | Unset):
        pagespeed_enabled (bool | None | Unset):
        pagespeed_excluded_locations (list[int] | None | Unset):
        pagespeed_interval (int | None | Unset):
        ping_count (int | None | Unset):
        port (int | None | Unset):
        project_id (int | None | Unset):
        response_assertions (list[Any] | None | Unset):
        runbook_url (None | str | Unset):
        schedule_type (None | ScheduleType | Unset):
        service_id (int | None | Unset):
        ssl_verify (bool | None | Unset):
        timeout (int | None | Unset):
        traceroute_on_timeout (bool | None | Unset):
        type_ (None | str | Unset):
        url (None | str | Unset):
    """

    alert_after_failures: int | None | Unset = UNSET
    api_scenario_secrets: CheckUpdateApiScenarioSecretsType0 | None | Unset = UNSET
    api_scenario_steps: CheckUpdateApiScenarioStepsType0 | None | Unset = UNSET
    assigned_agent_id: int | None | Unset = UNSET
    assigned_agent_ids: list[int] | None | Unset = UNSET
    auth_bearer_token: None | str | Unset = UNSET
    auth_method: AuthMethod | None | Unset = UNSET
    auth_password: None | str | Unset = UNSET
    auth_username: None | str | Unset = UNSET
    bot_ua_comparison_enabled: bool | None | Unset = UNSET
    bot_ua_interval: int | None | Unset = UNSET
    check_source_critical: CheckUpdateCheckSourceCriticalType0 | None | Unset = UNSET
    content_change_enabled: bool | None | Unset = UNSET
    content_change_severity: None | str | Unset = UNSET
    content_ignore_patterns: list[str] | None | Unset = UNSET
    content_match_attribute: None | str | Unset = UNSET
    content_match_case_sensitive: bool | None | Unset = UNSET
    content_match_enabled: bool | None | Unset = UNSET
    content_match_extract: None | str | Unset = UNSET
    content_match_selector: None | str | Unset = UNSET
    content_match_text: None | str | Unset = UNSET
    content_match_type: None | str | Unset = UNSET
    cron_expression: None | str | Unset = UNSET
    cron_timezone: None | str | Unset = UNSET
    db_expected_result: None | str | Unset = UNSET
    db_host: None | str | Unset = UNSET
    db_name: None | str | Unset = UNSET
    db_password: None | str | Unset = UNSET
    db_port: int | None | Unset = UNSET
    db_query: None | str | Unset = UNSET
    db_ssl_enabled: bool | None | Unset = UNSET
    db_type: None | str | Unset = UNSET
    db_username: None | str | Unset = UNSET
    description: None | str | Unset = UNSET
    dns_change_alert_channel_ids: None | str | Unset = UNSET
    dns_change_detection_enabled: bool | None | Unset = UNSET
    dns_dkim_selector: None | str | Unset = UNSET
    dns_dnssec_enabled: bool | None | Unset = UNSET
    dns_expected_ips: list[str] | None | Unset = UNSET
    dns_expected_value: None | str | Unset = UNSET
    dns_hijack_alert_channel_ids: None | str | Unset = UNSET
    dns_hijack_alert_enabled: bool | None | Unset = UNSET
    dns_multi_record_enabled: bool | None | Unset = UNSET
    dns_record_type: None | str | Unset = UNSET
    dns_records_config: CheckUpdateDnsRecordsConfigType0 | None | Unset = UNSET
    dns_server: None | str | Unset = UNSET
    dns_soa_alert_on_change: bool | None | Unset = UNSET
    dns_txt_monitoring_enabled: bool | None | Unset = UNSET
    escalation_policy_id: int | None | Unset = UNSET
    expected_status_codes: list[int] | None | Unset = UNSET
    flap_detection_enabled: bool | None | Unset = UNSET
    flap_threshold: int | None | Unset = UNSET
    flap_window_minutes: int | None | Unset = UNSET
    ftp_passive: bool | None | Unset = UNSET
    ftp_password: None | str | Unset = UNSET
    ftp_path: None | str | Unset = UNSET
    ftp_protocol: None | str | Unset = UNSET
    ftp_username: None | str | Unset = UNSET
    geo_content_consistency_enabled: bool | None | Unset = UNSET
    geo_excluded_locations: list[int] | None | Unset = UNSET
    geo_monitoring_enabled: bool | None | Unset = UNSET
    grace_period: int | None | Unset = UNSET
    host: None | str | Unset = UNSET
    http_body: None | str | Unset = UNSET
    http_body_type: None | str | Unset = UNSET
    http_follow_redirects: bool | None | Unset = UNSET
    http_form_check_after_login_url: None | str | Unset = UNSET
    http_form_login_data: CheckUpdateHttpFormLoginDataType0 | None | Unset = UNSET
    http_form_login_enabled: bool | None | Unset = UNSET
    http_form_login_success_text: None | str | Unset = UNSET
    http_form_login_url: None | str | Unset = UNSET
    http_headers: CheckUpdateHttpHeadersType0 | None | Unset = UNSET
    http_method: None | str | Unset = UNSET
    interval: int | None | Unset = UNSET
    is_active: bool | None | Unset = UNSET
    mail_blacklist_servers: None | str | Unset = UNSET
    mail_check_blacklist: bool | None | Unset = UNSET
    mail_check_dkim: bool | None | Unset = UNSET
    mail_check_dmarc: bool | None | Unset = UNSET
    mail_check_ptr: bool | None | Unset = UNSET
    mail_check_spf: bool | None | Unset = UNSET
    mail_dkim_selectors: None | str | Unset = UNSET
    mail_domain: None | str | Unset = UNSET
    mail_imap_enabled: bool | None | Unset = UNSET
    mail_imap_port: int | None | Unset = UNSET
    mail_imap_ssl: bool | None | Unset = UNSET
    mail_pop3_enabled: bool | None | Unset = UNSET
    mail_pop3_port: int | None | Unset = UNSET
    mail_pop3_ssl: bool | None | Unset = UNSET
    mail_smtp_enabled: bool | None | Unset = UNSET
    mail_smtp_open_relay: bool | None | Unset = UNSET
    mail_smtp_port: int | None | Unset = UNSET
    mail_smtp_starttls: bool | None | Unset = UNSET
    name: None | str | Unset = UNSET
    oidc_config: CheckUpdateOidcConfigType0 | None | Unset = UNSET
    pagespeed_budget_load_ms: int | None | Unset = UNSET
    pagespeed_budget_score: int | None | Unset = UNSET
    pagespeed_budget_size_kb: int | None | Unset = UNSET
    pagespeed_enabled: bool | None | Unset = UNSET
    pagespeed_excluded_locations: list[int] | None | Unset = UNSET
    pagespeed_interval: int | None | Unset = UNSET
    ping_count: int | None | Unset = UNSET
    port: int | None | Unset = UNSET
    project_id: int | None | Unset = UNSET
    response_assertions: list[Any] | None | Unset = UNSET
    runbook_url: None | str | Unset = UNSET
    schedule_type: None | ScheduleType | Unset = UNSET
    service_id: int | None | Unset = UNSET
    ssl_verify: bool | None | Unset = UNSET
    timeout: int | None | Unset = UNSET
    traceroute_on_timeout: bool | None | Unset = UNSET
    type_: None | str | Unset = UNSET
    url: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.check_update_api_scenario_secrets_type_0 import (
            CheckUpdateApiScenarioSecretsType0,
        )
        from ..models.check_update_api_scenario_steps_type_0 import (
            CheckUpdateApiScenarioStepsType0,
        )
        from ..models.check_update_check_source_critical_type_0 import (
            CheckUpdateCheckSourceCriticalType0,
        )
        from ..models.check_update_dns_records_config_type_0 import (
            CheckUpdateDnsRecordsConfigType0,
        )
        from ..models.check_update_http_form_login_data_type_0 import (
            CheckUpdateHttpFormLoginDataType0,
        )
        from ..models.check_update_http_headers_type_0 import (
            CheckUpdateHttpHeadersType0,
        )
        from ..models.check_update_oidc_config_type_0 import CheckUpdateOidcConfigType0

        alert_after_failures: int | None | Unset
        if isinstance(self.alert_after_failures, Unset):
            alert_after_failures = UNSET
        else:
            alert_after_failures = self.alert_after_failures

        api_scenario_secrets: dict[str, Any] | None | Unset
        if isinstance(self.api_scenario_secrets, Unset):
            api_scenario_secrets = UNSET
        elif isinstance(self.api_scenario_secrets, CheckUpdateApiScenarioSecretsType0):
            api_scenario_secrets = self.api_scenario_secrets.to_dict()
        else:
            api_scenario_secrets = self.api_scenario_secrets

        api_scenario_steps: dict[str, Any] | None | Unset
        if isinstance(self.api_scenario_steps, Unset):
            api_scenario_steps = UNSET
        elif isinstance(self.api_scenario_steps, CheckUpdateApiScenarioStepsType0):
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

        auth_bearer_token: None | str | Unset
        if isinstance(self.auth_bearer_token, Unset):
            auth_bearer_token = UNSET
        else:
            auth_bearer_token = self.auth_bearer_token

        auth_method: None | str | Unset
        if isinstance(self.auth_method, Unset):
            auth_method = UNSET
        elif isinstance(self.auth_method, AuthMethod):
            auth_method = self.auth_method.value
        else:
            auth_method = self.auth_method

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

        check_source_critical: dict[str, Any] | None | Unset
        if isinstance(self.check_source_critical, Unset):
            check_source_critical = UNSET
        elif isinstance(
            self.check_source_critical, CheckUpdateCheckSourceCriticalType0
        ):
            check_source_critical = self.check_source_critical.to_dict()
        else:
            check_source_critical = self.check_source_critical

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

        dns_dkim_selector: None | str | Unset
        if isinstance(self.dns_dkim_selector, Unset):
            dns_dkim_selector = UNSET
        else:
            dns_dkim_selector = self.dns_dkim_selector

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
        elif isinstance(self.dns_records_config, CheckUpdateDnsRecordsConfigType0):
            dns_records_config = self.dns_records_config.to_dict()
        else:
            dns_records_config = self.dns_records_config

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

        dns_txt_monitoring_enabled: bool | None | Unset
        if isinstance(self.dns_txt_monitoring_enabled, Unset):
            dns_txt_monitoring_enabled = UNSET
        else:
            dns_txt_monitoring_enabled = self.dns_txt_monitoring_enabled

        escalation_policy_id: int | None | Unset
        if isinstance(self.escalation_policy_id, Unset):
            escalation_policy_id = UNSET
        else:
            escalation_policy_id = self.escalation_policy_id

        expected_status_codes: list[int] | None | Unset
        if isinstance(self.expected_status_codes, Unset):
            expected_status_codes = UNSET
        elif isinstance(self.expected_status_codes, list):
            expected_status_codes = self.expected_status_codes

        else:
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

        grace_period: int | None | Unset
        if isinstance(self.grace_period, Unset):
            grace_period = UNSET
        else:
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

        http_form_login_data: dict[str, Any] | None | Unset
        if isinstance(self.http_form_login_data, Unset):
            http_form_login_data = UNSET
        elif isinstance(self.http_form_login_data, CheckUpdateHttpFormLoginDataType0):
            http_form_login_data = self.http_form_login_data.to_dict()
        else:
            http_form_login_data = self.http_form_login_data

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
        elif isinstance(self.http_headers, CheckUpdateHttpHeadersType0):
            http_headers = self.http_headers.to_dict()
        else:
            http_headers = self.http_headers

        http_method: None | str | Unset
        if isinstance(self.http_method, Unset):
            http_method = UNSET
        else:
            http_method = self.http_method

        interval: int | None | Unset
        if isinstance(self.interval, Unset):
            interval = UNSET
        else:
            interval = self.interval

        is_active: bool | None | Unset
        if isinstance(self.is_active, Unset):
            is_active = UNSET
        else:
            is_active = self.is_active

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

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        oidc_config: dict[str, Any] | None | Unset
        if isinstance(self.oidc_config, Unset):
            oidc_config = UNSET
        elif isinstance(self.oidc_config, CheckUpdateOidcConfigType0):
            oidc_config = self.oidc_config.to_dict()
        else:
            oidc_config = self.oidc_config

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

        pagespeed_interval: int | None | Unset
        if isinstance(self.pagespeed_interval, Unset):
            pagespeed_interval = UNSET
        else:
            pagespeed_interval = self.pagespeed_interval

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

        response_assertions: list[Any] | None | Unset
        if isinstance(self.response_assertions, Unset):
            response_assertions = UNSET
        elif isinstance(self.response_assertions, list):
            response_assertions = self.response_assertions

        else:
            response_assertions = self.response_assertions

        runbook_url: None | str | Unset
        if isinstance(self.runbook_url, Unset):
            runbook_url = UNSET
        else:
            runbook_url = self.runbook_url

        schedule_type: None | str | Unset
        if isinstance(self.schedule_type, Unset):
            schedule_type = UNSET
        elif isinstance(self.schedule_type, ScheduleType):
            schedule_type = self.schedule_type.value
        else:
            schedule_type = self.schedule_type

        service_id: int | None | Unset
        if isinstance(self.service_id, Unset):
            service_id = UNSET
        else:
            service_id = self.service_id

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

        type_: None | str | Unset
        if isinstance(self.type_, Unset):
            type_ = UNSET
        else:
            type_ = self.type_

        url: None | str | Unset
        if isinstance(self.url, Unset):
            url = UNSET
        else:
            url = self.url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if alert_after_failures is not UNSET:
            field_dict["alert_after_failures"] = alert_after_failures
        if api_scenario_secrets is not UNSET:
            field_dict["api_scenario_secrets"] = api_scenario_secrets
        if api_scenario_steps is not UNSET:
            field_dict["api_scenario_steps"] = api_scenario_steps
        if assigned_agent_id is not UNSET:
            field_dict["assigned_agent_id"] = assigned_agent_id
        if assigned_agent_ids is not UNSET:
            field_dict["assigned_agent_ids"] = assigned_agent_ids
        if auth_bearer_token is not UNSET:
            field_dict["auth_bearer_token"] = auth_bearer_token
        if auth_method is not UNSET:
            field_dict["auth_method"] = auth_method
        if auth_password is not UNSET:
            field_dict["auth_password"] = auth_password
        if auth_username is not UNSET:
            field_dict["auth_username"] = auth_username
        if bot_ua_comparison_enabled is not UNSET:
            field_dict["bot_ua_comparison_enabled"] = bot_ua_comparison_enabled
        if bot_ua_interval is not UNSET:
            field_dict["bot_ua_interval"] = bot_ua_interval
        if check_source_critical is not UNSET:
            field_dict["check_source_critical"] = check_source_critical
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
        if cron_expression is not UNSET:
            field_dict["cron_expression"] = cron_expression
        if cron_timezone is not UNSET:
            field_dict["cron_timezone"] = cron_timezone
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
        if dns_change_alert_channel_ids is not UNSET:
            field_dict["dns_change_alert_channel_ids"] = dns_change_alert_channel_ids
        if dns_change_detection_enabled is not UNSET:
            field_dict["dns_change_detection_enabled"] = dns_change_detection_enabled
        if dns_dkim_selector is not UNSET:
            field_dict["dns_dkim_selector"] = dns_dkim_selector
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
        if dns_server is not UNSET:
            field_dict["dns_server"] = dns_server
        if dns_soa_alert_on_change is not UNSET:
            field_dict["dns_soa_alert_on_change"] = dns_soa_alert_on_change
        if dns_txt_monitoring_enabled is not UNSET:
            field_dict["dns_txt_monitoring_enabled"] = dns_txt_monitoring_enabled
        if escalation_policy_id is not UNSET:
            field_dict["escalation_policy_id"] = escalation_policy_id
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
        if http_form_login_data is not UNSET:
            field_dict["http_form_login_data"] = http_form_login_data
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
        if is_active is not UNSET:
            field_dict["is_active"] = is_active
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
        if mail_smtp_enabled is not UNSET:
            field_dict["mail_smtp_enabled"] = mail_smtp_enabled
        if mail_smtp_open_relay is not UNSET:
            field_dict["mail_smtp_open_relay"] = mail_smtp_open_relay
        if mail_smtp_port is not UNSET:
            field_dict["mail_smtp_port"] = mail_smtp_port
        if mail_smtp_starttls is not UNSET:
            field_dict["mail_smtp_starttls"] = mail_smtp_starttls
        if name is not UNSET:
            field_dict["name"] = name
        if oidc_config is not UNSET:
            field_dict["oidc_config"] = oidc_config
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
        if pagespeed_interval is not UNSET:
            field_dict["pagespeed_interval"] = pagespeed_interval
        if ping_count is not UNSET:
            field_dict["ping_count"] = ping_count
        if port is not UNSET:
            field_dict["port"] = port
        if project_id is not UNSET:
            field_dict["project_id"] = project_id
        if response_assertions is not UNSET:
            field_dict["response_assertions"] = response_assertions
        if runbook_url is not UNSET:
            field_dict["runbook_url"] = runbook_url
        if schedule_type is not UNSET:
            field_dict["schedule_type"] = schedule_type
        if service_id is not UNSET:
            field_dict["service_id"] = service_id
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

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.check_update_api_scenario_secrets_type_0 import (
            CheckUpdateApiScenarioSecretsType0,
        )
        from ..models.check_update_api_scenario_steps_type_0 import (
            CheckUpdateApiScenarioStepsType0,
        )
        from ..models.check_update_check_source_critical_type_0 import (
            CheckUpdateCheckSourceCriticalType0,
        )
        from ..models.check_update_dns_records_config_type_0 import (
            CheckUpdateDnsRecordsConfigType0,
        )
        from ..models.check_update_http_form_login_data_type_0 import (
            CheckUpdateHttpFormLoginDataType0,
        )
        from ..models.check_update_http_headers_type_0 import (
            CheckUpdateHttpHeadersType0,
        )
        from ..models.check_update_oidc_config_type_0 import CheckUpdateOidcConfigType0

        d = dict(src_dict)

        def _parse_alert_after_failures(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        alert_after_failures = _parse_alert_after_failures(
            d.pop("alert_after_failures", UNSET)
        )

        def _parse_api_scenario_secrets(
            data: object,
        ) -> CheckUpdateApiScenarioSecretsType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                api_scenario_secrets_type_0 = (
                    CheckUpdateApiScenarioSecretsType0.from_dict(data)
                )

                return api_scenario_secrets_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CheckUpdateApiScenarioSecretsType0 | None | Unset, data)

        api_scenario_secrets = _parse_api_scenario_secrets(
            d.pop("api_scenario_secrets", UNSET)
        )

        def _parse_api_scenario_steps(
            data: object,
        ) -> CheckUpdateApiScenarioStepsType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                api_scenario_steps_type_0 = CheckUpdateApiScenarioStepsType0.from_dict(
                    data
                )

                return api_scenario_steps_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CheckUpdateApiScenarioStepsType0 | None | Unset, data)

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

        def _parse_auth_bearer_token(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        auth_bearer_token = _parse_auth_bearer_token(d.pop("auth_bearer_token", UNSET))

        def _parse_auth_method(data: object) -> AuthMethod | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                auth_method_type_0 = AuthMethod(data)

                return auth_method_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AuthMethod | None | Unset, data)

        auth_method = _parse_auth_method(d.pop("auth_method", UNSET))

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

        def _parse_check_source_critical(
            data: object,
        ) -> CheckUpdateCheckSourceCriticalType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                check_source_critical_type_0 = (
                    CheckUpdateCheckSourceCriticalType0.from_dict(data)
                )

                return check_source_critical_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CheckUpdateCheckSourceCriticalType0 | None | Unset, data)

        check_source_critical = _parse_check_source_critical(
            d.pop("check_source_critical", UNSET)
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

        def _parse_dns_dkim_selector(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        dns_dkim_selector = _parse_dns_dkim_selector(d.pop("dns_dkim_selector", UNSET))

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
        ) -> CheckUpdateDnsRecordsConfigType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                dns_records_config_type_0 = CheckUpdateDnsRecordsConfigType0.from_dict(
                    data
                )

                return dns_records_config_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CheckUpdateDnsRecordsConfigType0 | None | Unset, data)

        dns_records_config = _parse_dns_records_config(
            d.pop("dns_records_config", UNSET)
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

        def _parse_dns_txt_monitoring_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        dns_txt_monitoring_enabled = _parse_dns_txt_monitoring_enabled(
            d.pop("dns_txt_monitoring_enabled", UNSET)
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

        def _parse_expected_status_codes(data: object) -> list[int] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                expected_status_codes_type_0 = cast(list[int], data)

                return expected_status_codes_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int] | None | Unset, data)

        expected_status_codes = _parse_expected_status_codes(
            d.pop("expected_status_codes", UNSET)
        )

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

        def _parse_grace_period(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        grace_period = _parse_grace_period(d.pop("grace_period", UNSET))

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

        def _parse_http_form_login_data(
            data: object,
        ) -> CheckUpdateHttpFormLoginDataType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                http_form_login_data_type_0 = (
                    CheckUpdateHttpFormLoginDataType0.from_dict(data)
                )

                return http_form_login_data_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CheckUpdateHttpFormLoginDataType0 | None | Unset, data)

        http_form_login_data = _parse_http_form_login_data(
            d.pop("http_form_login_data", UNSET)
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
        ) -> CheckUpdateHttpHeadersType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                http_headers_type_0 = CheckUpdateHttpHeadersType0.from_dict(data)

                return http_headers_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CheckUpdateHttpHeadersType0 | None | Unset, data)

        http_headers = _parse_http_headers(d.pop("http_headers", UNSET))

        def _parse_http_method(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        http_method = _parse_http_method(d.pop("http_method", UNSET))

        def _parse_interval(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        interval = _parse_interval(d.pop("interval", UNSET))

        def _parse_is_active(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_active = _parse_is_active(d.pop("is_active", UNSET))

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

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_oidc_config(
            data: object,
        ) -> CheckUpdateOidcConfigType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                oidc_config_type_0 = CheckUpdateOidcConfigType0.from_dict(data)

                return oidc_config_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CheckUpdateOidcConfigType0 | None | Unset, data)

        oidc_config = _parse_oidc_config(d.pop("oidc_config", UNSET))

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

        def _parse_pagespeed_interval(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        pagespeed_interval = _parse_pagespeed_interval(
            d.pop("pagespeed_interval", UNSET)
        )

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

        def _parse_runbook_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        runbook_url = _parse_runbook_url(d.pop("runbook_url", UNSET))

        def _parse_schedule_type(data: object) -> None | ScheduleType | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                schedule_type_type_0 = ScheduleType(data)

                return schedule_type_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ScheduleType | Unset, data)

        schedule_type = _parse_schedule_type(d.pop("schedule_type", UNSET))

        def _parse_service_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        service_id = _parse_service_id(d.pop("service_id", UNSET))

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

        def _parse_type_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        type_ = _parse_type_(d.pop("type", UNSET))

        def _parse_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        url = _parse_url(d.pop("url", UNSET))

        check_update = cls(
            alert_after_failures=alert_after_failures,
            api_scenario_secrets=api_scenario_secrets,
            api_scenario_steps=api_scenario_steps,
            assigned_agent_id=assigned_agent_id,
            assigned_agent_ids=assigned_agent_ids,
            auth_bearer_token=auth_bearer_token,
            auth_method=auth_method,
            auth_password=auth_password,
            auth_username=auth_username,
            bot_ua_comparison_enabled=bot_ua_comparison_enabled,
            bot_ua_interval=bot_ua_interval,
            check_source_critical=check_source_critical,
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
            cron_expression=cron_expression,
            cron_timezone=cron_timezone,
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
            dns_change_alert_channel_ids=dns_change_alert_channel_ids,
            dns_change_detection_enabled=dns_change_detection_enabled,
            dns_dkim_selector=dns_dkim_selector,
            dns_dnssec_enabled=dns_dnssec_enabled,
            dns_expected_ips=dns_expected_ips,
            dns_expected_value=dns_expected_value,
            dns_hijack_alert_channel_ids=dns_hijack_alert_channel_ids,
            dns_hijack_alert_enabled=dns_hijack_alert_enabled,
            dns_multi_record_enabled=dns_multi_record_enabled,
            dns_record_type=dns_record_type,
            dns_records_config=dns_records_config,
            dns_server=dns_server,
            dns_soa_alert_on_change=dns_soa_alert_on_change,
            dns_txt_monitoring_enabled=dns_txt_monitoring_enabled,
            escalation_policy_id=escalation_policy_id,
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
            http_form_login_data=http_form_login_data,
            http_form_login_enabled=http_form_login_enabled,
            http_form_login_success_text=http_form_login_success_text,
            http_form_login_url=http_form_login_url,
            http_headers=http_headers,
            http_method=http_method,
            interval=interval,
            is_active=is_active,
            mail_blacklist_servers=mail_blacklist_servers,
            mail_check_blacklist=mail_check_blacklist,
            mail_check_dkim=mail_check_dkim,
            mail_check_dmarc=mail_check_dmarc,
            mail_check_ptr=mail_check_ptr,
            mail_check_spf=mail_check_spf,
            mail_dkim_selectors=mail_dkim_selectors,
            mail_domain=mail_domain,
            mail_imap_enabled=mail_imap_enabled,
            mail_imap_port=mail_imap_port,
            mail_imap_ssl=mail_imap_ssl,
            mail_pop3_enabled=mail_pop3_enabled,
            mail_pop3_port=mail_pop3_port,
            mail_pop3_ssl=mail_pop3_ssl,
            mail_smtp_enabled=mail_smtp_enabled,
            mail_smtp_open_relay=mail_smtp_open_relay,
            mail_smtp_port=mail_smtp_port,
            mail_smtp_starttls=mail_smtp_starttls,
            name=name,
            oidc_config=oidc_config,
            pagespeed_budget_load_ms=pagespeed_budget_load_ms,
            pagespeed_budget_score=pagespeed_budget_score,
            pagespeed_budget_size_kb=pagespeed_budget_size_kb,
            pagespeed_enabled=pagespeed_enabled,
            pagespeed_excluded_locations=pagespeed_excluded_locations,
            pagespeed_interval=pagespeed_interval,
            ping_count=ping_count,
            port=port,
            project_id=project_id,
            response_assertions=response_assertions,
            runbook_url=runbook_url,
            schedule_type=schedule_type,
            service_id=service_id,
            ssl_verify=ssl_verify,
            timeout=timeout,
            traceroute_on_timeout=traceroute_on_timeout,
            type_=type_,
            url=url,
        )

        check_update.additional_properties = d
        return check_update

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
