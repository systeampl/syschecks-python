"""Auto-generated resource facade. Do not edit by hand."""
from __future__ import annotations

from syschecks._sdk.models.add_check_dependency_body import AddCheckDependencyBody
from syschecks._sdk.models.body_add_check_provider_dependency_api_checks_check_id_provider_dependencies_post import BodyAddCheckProviderDependencyApiChecksCheckIdProviderDependenciesPost
from syschecks._sdk.models.body_update_check_provider_dependency_api_checks_check_id_provider_dependencies_link_id_put import BodyUpdateCheckProviderDependencyApiChecksCheckIdProviderDependenciesLinkIdPut
from syschecks._sdk.models.bulk_check_action import BulkCheckAction
from syschecks._sdk.models.check_agent_event_response import CheckAgentEventResponse
from syschecks._sdk.models.check_channel_assignment import CheckChannelAssignment
from syschecks._sdk.models.check_create import CheckCreate
from syschecks._sdk.models.check_log_paginated_response import CheckLogPaginatedResponse
from syschecks._sdk.models.check_preferences_update import CheckPreferencesUpdate
from syschecks._sdk.models.check_response import CheckResponse
from syschecks._sdk.models.check_run_now_response import CheckRunNowResponse
from syschecks._sdk.models.check_run_response import CheckRunResponse
from syschecks._sdk.models.check_update import CheckUpdate
from syschecks._sdk.models.dns_hijack_alert_config import DnsHijackAlertConfig
from syschecks._sdk.models.dns_multi_record_config import DnsMultiRecordConfig
from syschecks._sdk.models.http_validation_error import HTTPValidationError
from syschecks._sdk.models.notification_channel_brief import NotificationChannelBrief
from syschecks._sdk.models.slo_create import SLOCreate
from syschecks._sdk.models.slo_response import SLOResponse
from syschecks._sdk.models.slo_status_response import SLOStatusResponse
from syschecks._sdk.models.slo_summary_response import SLOSummaryResponse
from syschecks._sdk.models.slo_update import SLOUpdate
from syschecks._sdk.models.test_alert_request import TestAlertRequest
from syschecks._sdk.types import UNSET
from syschecks._sdk.types import Unset
from typing import Any
from .._sdk.api.checks import acknowledge_check_slo as _acknowledge_check_slo
from .._sdk.api.checks import add_check_dependency as _add_check_dependency
from .._sdk.api.checks import add_check_provider_dependency as _add_check_provider_dependency
from .._sdk.api.checks import approve_dns_snapshot as _approve_dns_snapshot
from .._sdk.api.checks import bulk_check_action as _bulk_check_action
from .._sdk.api.checks import clone_check as _clone_check
from .._sdk.api.checks import create_check_slo as _create_check_slo
from .._sdk.api.checks import create_new_check as _create_new_check
from .._sdk.api.checks import delete_check_provider_dependency as _delete_check_provider_dependency
from .._sdk.api.checks import delete_check_slo as _delete_check_slo
from .._sdk.api.checks import export_check_incidents_csv as _export_check_incidents_csv
from .._sdk.api.checks import export_check_logs_csv as _export_check_logs_csv
from .._sdk.api.checks import get_check_agent_events as _get_check_agent_events
from .._sdk.api.checks import get_check_channels as _get_check_channels
from .._sdk.api.checks import get_check_dependencies as _get_check_dependencies
from .._sdk.api.checks import get_check_details as _get_check_details
from .._sdk.api.checks import get_check_heatmap as _get_check_heatmap
from .._sdk.api.checks import get_check_incident_detail as _get_check_incident_detail
from .._sdk.api.checks import get_check_incidents as _get_check_incidents
from .._sdk.api.checks import get_check_logs as _get_check_logs
from .._sdk.api.checks import get_check_pagespeed_history as _get_check_pagespeed_history
from .._sdk.api.checks import get_check_preferences as _get_check_preferences
from .._sdk.api.checks import get_check_provider_dependencies as _get_check_provider_dependencies
from .._sdk.api.checks import get_check_sla as _get_check_sla
from .._sdk.api.checks import get_check_slo as _get_check_slo
from .._sdk.api.checks import get_check_stats as _get_check_stats
from .._sdk.api.checks import get_check_timeseries as _get_check_timeseries
from .._sdk.api.checks import get_check_timeseries_range as _get_check_timeseries_range
from .._sdk.api.checks import get_dns_multi_record as _get_dns_multi_record
from .._sdk.api.checks import get_dns_snapshot as _get_dns_snapshot
from .._sdk.api.checks import get_geo_histogram as _get_geo_histogram
from .._sdk.api.checks import get_oidc_realm_statuses as _get_oidc_realm_statuses
from .._sdk.api.checks import get_ping_source as _get_ping_source
from .._sdk.api.checks import get_region_percentiles as _get_region_percentiles
from .._sdk.api.checks import get_slo_summary as _get_slo_summary
from .._sdk.api.checks import get_status_grid as _get_status_grid
from .._sdk.api.checks import list_checks as _list_checks
from .._sdk.api.checks import refresh_check_slo as _refresh_check_slo
from .._sdk.api.checks import remove_check as _remove_check
from .._sdk.api.checks import remove_check_dependency as _remove_check_dependency
from .._sdk.api.checks import resolve_check_incident as _resolve_check_incident
from .._sdk.api.checks import send_test_alert as _send_test_alert
from .._sdk.api.checks import set_check_channels as _set_check_channels
from .._sdk.api.checks import update_check as _update_check
from .._sdk.api.checks import update_check_preferences as _update_check_preferences
from .._sdk.api.checks import update_check_provider_dependency as _update_check_provider_dependency
from .._sdk.api.checks import update_check_slo as _update_check_slo
from .._sdk.api.checks import update_dns_hijack_alerts as _update_dns_hijack_alerts
from .._sdk.api.checks import update_dns_multi_record as _update_dns_multi_record
from .._sdk.api.checks import update_domain_alerts as _update_domain_alerts
from .._sdk.api.checks import update_ssl_alerts as _update_ssl_alerts
from .. import _run_now
from .._run_now import DEFAULT_POLL_INTERVAL, DEFAULT_WAIT_TIMEOUT


class Checks:
    def __init__(self, client) -> None:
        self._client = client

    def acknowledge_check_slo(self, check_id: int) -> Any | HTTPValidationError | None:
        return _acknowledge_check_slo.sync(client=self._client, check_id=check_id)

    def add_check_dependency(self, check_id: int, *, body: AddCheckDependencyBody) -> Any | HTTPValidationError | None:
        return _add_check_dependency.sync(client=self._client, check_id=check_id, body=body)

    def add_check_provider_dependency(self, check_id: int, *, body: BodyAddCheckProviderDependencyApiChecksCheckIdProviderDependenciesPost) -> Any | HTTPValidationError | None:
        return _add_check_provider_dependency.sync(client=self._client, check_id=check_id, body=body)

    def approve_dns_snapshot(self, check_id: int) -> Any | HTTPValidationError | None:
        return _approve_dns_snapshot.sync(client=self._client, check_id=check_id)

    def bulk_check_action(self, *, body: BulkCheckAction) -> Any | HTTPValidationError | None:
        return _bulk_check_action.sync(client=self._client, body=body)

    def clone_check(self, check_id: int) -> CheckResponse | HTTPValidationError | None:
        return _clone_check.sync(client=self._client, check_id=check_id)

    def create_check_slo(self, check_id: int, *, body: SLOCreate) -> HTTPValidationError | SLOResponse | None:
        return _create_check_slo.sync(client=self._client, check_id=check_id, body=body)

    def create_new_check(self, *, body: CheckCreate) -> CheckResponse | HTTPValidationError | None:
        return _create_new_check.sync(client=self._client, body=body)

    def delete_check_provider_dependency(self, check_id: int, link_id: int) -> Any | HTTPValidationError | None:
        return _delete_check_provider_dependency.sync(client=self._client, check_id=check_id, link_id=link_id)

    def delete_check_slo(self, check_id: int, slo_id: int) -> Any | HTTPValidationError | None:
        return _delete_check_slo.sync(client=self._client, check_id=check_id, slo_id=slo_id)

    def export_check_incidents_csv(self, check_id: int, *, period: str | Unset = '90d') -> Any | HTTPValidationError | None:
        return _export_check_incidents_csv.sync(client=self._client, check_id=check_id, period=period)

    def export_check_logs_csv(self, check_id: int, *, limit: int | Unset = 500) -> Any | HTTPValidationError | None:
        return _export_check_logs_csv.sync(client=self._client, check_id=check_id, limit=limit)

    def get_check_agent_events(self, check_id: int, *, period: str | Unset = '24h') -> HTTPValidationError | list[CheckAgentEventResponse] | None:
        return _get_check_agent_events.sync(client=self._client, check_id=check_id, period=period)

    def get_check_channels(self, check_id: int) -> HTTPValidationError | list[NotificationChannelBrief] | None:
        return _get_check_channels.sync(client=self._client, check_id=check_id)

    def get_check_dependencies(self, check_id: int) -> Any | HTTPValidationError | None:
        return _get_check_dependencies.sync(client=self._client, check_id=check_id)

    def get_check_details(self, check_id: int) -> CheckResponse | HTTPValidationError | None:
        return _get_check_details.sync(client=self._client, check_id=check_id)

    def get_check_heatmap(self, check_id: int) -> Any | HTTPValidationError | None:
        return _get_check_heatmap.sync(client=self._client, check_id=check_id)

    def get_check_incident_detail(self, check_id: int, log_id: int) -> Any | HTTPValidationError | None:
        return _get_check_incident_detail.sync(client=self._client, check_id=check_id, log_id=log_id)

    def get_check_incidents(self, check_id: int, *, limit: int | Unset = 20, period: str | Unset = '90d') -> Any | HTTPValidationError | None:
        return _get_check_incidents.sync(client=self._client, check_id=check_id, limit=limit, period=period)

    def get_check_logs(self, check_id: int, *, limit: int | Unset = 100, offset: int | Unset = 0, period: str | Unset = '24h') -> CheckLogPaginatedResponse | HTTPValidationError | None:
        return _get_check_logs.sync(client=self._client, check_id=check_id, limit=limit, offset=offset, period=period)

    def get_check_pagespeed_history(self, check_id: int, *, days: int | Unset = 30) -> Any | HTTPValidationError | None:
        return _get_check_pagespeed_history.sync(client=self._client, check_id=check_id, days=days)

    def get_check_preferences(self, check_id: int) -> Any | HTTPValidationError | None:
        return _get_check_preferences.sync(client=self._client, check_id=check_id)

    def get_check_provider_dependencies(self, check_id: int) -> Any | HTTPValidationError | None:
        return _get_check_provider_dependencies.sync(client=self._client, check_id=check_id)

    def get_check_run(self, check_id: int, run_id: str) -> CheckRunResponse | HTTPValidationError | None:
        """Read a Run Now run. Raises RateLimitedError (retry_after) on 429."""
        return _run_now.get_check_run(self._client, check_id, run_id)

    def get_check_sla(self, check_id: int) -> Any | HTTPValidationError | None:
        return _get_check_sla.sync(client=self._client, check_id=check_id)

    def get_check_slo(self, check_id: int) -> HTTPValidationError | SLOStatusResponse | None:
        return _get_check_slo.sync(client=self._client, check_id=check_id)

    def get_check_stats(self, check_id: int, *, period: str | Unset = '24h') -> Any | HTTPValidationError | None:
        return _get_check_stats.sync(client=self._client, check_id=check_id, period=period)

    def get_check_timeseries(self, check_id: int, *, period: str | Unset = '24h') -> Any | HTTPValidationError | None:
        return _get_check_timeseries.sync(client=self._client, check_id=check_id, period=period)

    def get_check_timeseries_range(self, check_id: int, *, start_time: str, end_time: str, max_points: int | Unset = 200) -> Any | HTTPValidationError | None:
        return _get_check_timeseries_range.sync(client=self._client, check_id=check_id, start_time=start_time, end_time=end_time, max_points=max_points)

    def get_dns_multi_record(self, check_id: int) -> Any | HTTPValidationError | None:
        return _get_dns_multi_record.sync(client=self._client, check_id=check_id)

    def get_dns_snapshot(self, check_id: int) -> Any | HTTPValidationError | None:
        return _get_dns_snapshot.sync(client=self._client, check_id=check_id)

    def get_geo_histogram(self, check_id: int, *, locations: str | Unset | None = UNSET, period: str | Unset = '24h') -> Any | HTTPValidationError | None:
        return _get_geo_histogram.sync(client=self._client, check_id=check_id, locations=locations, period=period)

    def get_oidc_realm_statuses(self, check_id: int) -> Any | HTTPValidationError | None:
        return _get_oidc_realm_statuses.sync(client=self._client, check_id=check_id)

    def get_ping_source(self, check_id: int) -> Any | HTTPValidationError | None:
        return _get_ping_source.sync(client=self._client, check_id=check_id)

    def get_region_percentiles(self, check_id: int, *, period: str | Unset = '24h') -> Any | HTTPValidationError | None:
        return _get_region_percentiles.sync(client=self._client, check_id=check_id, period=period)

    def get_slo_summary(self) -> SLOSummaryResponse | None:
        return _get_slo_summary.sync(client=self._client)

    def get_status_grid(self, *, check_ids: str | Unset = '', range_: str | Unset = '7d') -> Any | HTTPValidationError | None:
        return _get_status_grid.sync(client=self._client, check_ids=check_ids, range_=range_)

    def list_checks(self, *, status: bool | Unset | None = UNSET, sort_by: str | Unset | None = 'created_at', order: str | Unset | None = 'asc', user_id: int | Unset | None = UNSET, org_id: int | Unset | None = UNSET, org_ids: str | Unset | None = UNSET, project_id: int | Unset | None = UNSET, limit: int | Unset = 100, offset: int | Unset = 0) -> HTTPValidationError | list[CheckResponse] | None:
        return _list_checks.sync(client=self._client, status=status, sort_by=sort_by, order=order, user_id=user_id, org_id=org_id, org_ids=org_ids, project_id=project_id, limit=limit, offset=offset)

    def refresh_check_slo(self, check_id: int, slo_id: int) -> HTTPValidationError | SLOStatusResponse | None:
        return _refresh_check_slo.sync(client=self._client, check_id=check_id, slo_id=slo_id)

    def remove_check(self, check_id: int) -> Any | HTTPValidationError | None:
        return _remove_check.sync(client=self._client, check_id=check_id)

    def remove_check_dependency(self, check_id: int, dep_id: int) -> Any | HTTPValidationError | None:
        return _remove_check_dependency.sync(client=self._client, check_id=check_id, dep_id=dep_id)

    def resolve_check_incident(self, check_id: int, log_id: int) -> Any | HTTPValidationError | None:
        return _resolve_check_incident.sync(client=self._client, check_id=check_id, log_id=log_id)

    def run_check_now(self, check_id: int) -> CheckRunNowResponse | HTTPValidationError | None:
        """Queue an immediate run. Raises RateLimitedError (retry_after) on 429."""
        return _run_now.run_check_now(self._client, check_id)

    def send_test_alert(self, check_id: int, *, body: TestAlertRequest) -> Any | HTTPValidationError | None:
        return _send_test_alert.sync(client=self._client, check_id=check_id, body=body)

    def set_check_channels(self, check_id: int, *, body: CheckChannelAssignment) -> HTTPValidationError | list[NotificationChannelBrief] | None:
        return _set_check_channels.sync(client=self._client, check_id=check_id, body=body)

    def update_check(self, check_id: int, *, body: CheckUpdate) -> CheckResponse | HTTPValidationError | None:
        return _update_check.sync(client=self._client, check_id=check_id, body=body)

    def update_check_preferences(self, check_id: int, *, body: CheckPreferencesUpdate) -> Any | HTTPValidationError | None:
        return _update_check_preferences.sync(client=self._client, check_id=check_id, body=body)

    def update_check_provider_dependency(self, check_id: int, link_id: int, *, body: BodyUpdateCheckProviderDependencyApiChecksCheckIdProviderDependenciesLinkIdPut | Unset = UNSET) -> Any | HTTPValidationError | None:
        return _update_check_provider_dependency.sync(client=self._client, check_id=check_id, link_id=link_id, body=body)

    def update_check_slo(self, check_id: int, slo_id: int, *, body: SLOUpdate) -> HTTPValidationError | SLOResponse | None:
        return _update_check_slo.sync(client=self._client, check_id=check_id, slo_id=slo_id, body=body)

    def update_dns_hijack_alerts(self, check_id: int, *, body: DnsHijackAlertConfig) -> Any | HTTPValidationError | None:
        return _update_dns_hijack_alerts.sync(client=self._client, check_id=check_id, body=body)

    def update_dns_multi_record(self, check_id: int, *, body: DnsMultiRecordConfig) -> Any | HTTPValidationError | None:
        return _update_dns_multi_record.sync(client=self._client, check_id=check_id, body=body)

    def update_domain_alerts(self, check_id: int, *, domain_alert_enabled: bool, domain_alert_days: str | Unset = '30,14,7', domain_alert_channel_ids: str | Unset | None = UNSET) -> Any | HTTPValidationError | None:
        return _update_domain_alerts.sync(client=self._client, check_id=check_id, domain_alert_enabled=domain_alert_enabled, domain_alert_days=domain_alert_days, domain_alert_channel_ids=domain_alert_channel_ids)

    def update_ssl_alerts(self, check_id: int, *, ssl_alert_enabled: bool, ssl_alert_days: str | Unset = '30,14,3', ssl_alert_channel_ids: str | Unset | None = UNSET) -> Any | HTTPValidationError | None:
        return _update_ssl_alerts.sync(client=self._client, check_id=check_id, ssl_alert_enabled=ssl_alert_enabled, ssl_alert_days=ssl_alert_days, ssl_alert_channel_ids=ssl_alert_channel_ids)

    def wait_for_check_run(self, check_id: int, run_id: str, *, timeout: float = DEFAULT_WAIT_TIMEOUT, poll_interval: float = DEFAULT_POLL_INTERVAL) -> CheckRunResponse:
        """Poll a run (every poll_interval s, at least 3) until terminal; CheckRunWaitTimeout after `timeout` s."""
        return _run_now.wait_for_check_run(self._client, check_id, run_id, timeout=timeout, poll_interval=poll_interval)


class AsyncChecks:
    def __init__(self, client) -> None:
        self._client = client

    async def acknowledge_check_slo(self, check_id: int) -> Any | HTTPValidationError | None:
        return await _acknowledge_check_slo.asyncio(client=self._client, check_id=check_id)

    async def add_check_dependency(self, check_id: int, *, body: AddCheckDependencyBody) -> Any | HTTPValidationError | None:
        return await _add_check_dependency.asyncio(client=self._client, check_id=check_id, body=body)

    async def add_check_provider_dependency(self, check_id: int, *, body: BodyAddCheckProviderDependencyApiChecksCheckIdProviderDependenciesPost) -> Any | HTTPValidationError | None:
        return await _add_check_provider_dependency.asyncio(client=self._client, check_id=check_id, body=body)

    async def approve_dns_snapshot(self, check_id: int) -> Any | HTTPValidationError | None:
        return await _approve_dns_snapshot.asyncio(client=self._client, check_id=check_id)

    async def bulk_check_action(self, *, body: BulkCheckAction) -> Any | HTTPValidationError | None:
        return await _bulk_check_action.asyncio(client=self._client, body=body)

    async def clone_check(self, check_id: int) -> CheckResponse | HTTPValidationError | None:
        return await _clone_check.asyncio(client=self._client, check_id=check_id)

    async def create_check_slo(self, check_id: int, *, body: SLOCreate) -> HTTPValidationError | SLOResponse | None:
        return await _create_check_slo.asyncio(client=self._client, check_id=check_id, body=body)

    async def create_new_check(self, *, body: CheckCreate) -> CheckResponse | HTTPValidationError | None:
        return await _create_new_check.asyncio(client=self._client, body=body)

    async def delete_check_provider_dependency(self, check_id: int, link_id: int) -> Any | HTTPValidationError | None:
        return await _delete_check_provider_dependency.asyncio(client=self._client, check_id=check_id, link_id=link_id)

    async def delete_check_slo(self, check_id: int, slo_id: int) -> Any | HTTPValidationError | None:
        return await _delete_check_slo.asyncio(client=self._client, check_id=check_id, slo_id=slo_id)

    async def export_check_incidents_csv(self, check_id: int, *, period: str | Unset = '90d') -> Any | HTTPValidationError | None:
        return await _export_check_incidents_csv.asyncio(client=self._client, check_id=check_id, period=period)

    async def export_check_logs_csv(self, check_id: int, *, limit: int | Unset = 500) -> Any | HTTPValidationError | None:
        return await _export_check_logs_csv.asyncio(client=self._client, check_id=check_id, limit=limit)

    async def get_check_agent_events(self, check_id: int, *, period: str | Unset = '24h') -> HTTPValidationError | list[CheckAgentEventResponse] | None:
        return await _get_check_agent_events.asyncio(client=self._client, check_id=check_id, period=period)

    async def get_check_channels(self, check_id: int) -> HTTPValidationError | list[NotificationChannelBrief] | None:
        return await _get_check_channels.asyncio(client=self._client, check_id=check_id)

    async def get_check_dependencies(self, check_id: int) -> Any | HTTPValidationError | None:
        return await _get_check_dependencies.asyncio(client=self._client, check_id=check_id)

    async def get_check_details(self, check_id: int) -> CheckResponse | HTTPValidationError | None:
        return await _get_check_details.asyncio(client=self._client, check_id=check_id)

    async def get_check_heatmap(self, check_id: int) -> Any | HTTPValidationError | None:
        return await _get_check_heatmap.asyncio(client=self._client, check_id=check_id)

    async def get_check_incident_detail(self, check_id: int, log_id: int) -> Any | HTTPValidationError | None:
        return await _get_check_incident_detail.asyncio(client=self._client, check_id=check_id, log_id=log_id)

    async def get_check_incidents(self, check_id: int, *, limit: int | Unset = 20, period: str | Unset = '90d') -> Any | HTTPValidationError | None:
        return await _get_check_incidents.asyncio(client=self._client, check_id=check_id, limit=limit, period=period)

    async def get_check_logs(self, check_id: int, *, limit: int | Unset = 100, offset: int | Unset = 0, period: str | Unset = '24h') -> CheckLogPaginatedResponse | HTTPValidationError | None:
        return await _get_check_logs.asyncio(client=self._client, check_id=check_id, limit=limit, offset=offset, period=period)

    async def get_check_pagespeed_history(self, check_id: int, *, days: int | Unset = 30) -> Any | HTTPValidationError | None:
        return await _get_check_pagespeed_history.asyncio(client=self._client, check_id=check_id, days=days)

    async def get_check_preferences(self, check_id: int) -> Any | HTTPValidationError | None:
        return await _get_check_preferences.asyncio(client=self._client, check_id=check_id)

    async def get_check_provider_dependencies(self, check_id: int) -> Any | HTTPValidationError | None:
        return await _get_check_provider_dependencies.asyncio(client=self._client, check_id=check_id)

    async def get_check_run(self, check_id: int, run_id: str) -> CheckRunResponse | HTTPValidationError | None:
        """Read a Run Now run. Raises RateLimitedError (retry_after) on 429."""
        return await _run_now.aget_check_run(self._client, check_id, run_id)

    async def get_check_sla(self, check_id: int) -> Any | HTTPValidationError | None:
        return await _get_check_sla.asyncio(client=self._client, check_id=check_id)

    async def get_check_slo(self, check_id: int) -> HTTPValidationError | SLOStatusResponse | None:
        return await _get_check_slo.asyncio(client=self._client, check_id=check_id)

    async def get_check_stats(self, check_id: int, *, period: str | Unset = '24h') -> Any | HTTPValidationError | None:
        return await _get_check_stats.asyncio(client=self._client, check_id=check_id, period=period)

    async def get_check_timeseries(self, check_id: int, *, period: str | Unset = '24h') -> Any | HTTPValidationError | None:
        return await _get_check_timeseries.asyncio(client=self._client, check_id=check_id, period=period)

    async def get_check_timeseries_range(self, check_id: int, *, start_time: str, end_time: str, max_points: int | Unset = 200) -> Any | HTTPValidationError | None:
        return await _get_check_timeseries_range.asyncio(client=self._client, check_id=check_id, start_time=start_time, end_time=end_time, max_points=max_points)

    async def get_dns_multi_record(self, check_id: int) -> Any | HTTPValidationError | None:
        return await _get_dns_multi_record.asyncio(client=self._client, check_id=check_id)

    async def get_dns_snapshot(self, check_id: int) -> Any | HTTPValidationError | None:
        return await _get_dns_snapshot.asyncio(client=self._client, check_id=check_id)

    async def get_geo_histogram(self, check_id: int, *, locations: str | Unset | None = UNSET, period: str | Unset = '24h') -> Any | HTTPValidationError | None:
        return await _get_geo_histogram.asyncio(client=self._client, check_id=check_id, locations=locations, period=period)

    async def get_oidc_realm_statuses(self, check_id: int) -> Any | HTTPValidationError | None:
        return await _get_oidc_realm_statuses.asyncio(client=self._client, check_id=check_id)

    async def get_ping_source(self, check_id: int) -> Any | HTTPValidationError | None:
        return await _get_ping_source.asyncio(client=self._client, check_id=check_id)

    async def get_region_percentiles(self, check_id: int, *, period: str | Unset = '24h') -> Any | HTTPValidationError | None:
        return await _get_region_percentiles.asyncio(client=self._client, check_id=check_id, period=period)

    async def get_slo_summary(self) -> SLOSummaryResponse | None:
        return await _get_slo_summary.asyncio(client=self._client)

    async def get_status_grid(self, *, check_ids: str | Unset = '', range_: str | Unset = '7d') -> Any | HTTPValidationError | None:
        return await _get_status_grid.asyncio(client=self._client, check_ids=check_ids, range_=range_)

    async def list_checks(self, *, status: bool | Unset | None = UNSET, sort_by: str | Unset | None = 'created_at', order: str | Unset | None = 'asc', user_id: int | Unset | None = UNSET, org_id: int | Unset | None = UNSET, org_ids: str | Unset | None = UNSET, project_id: int | Unset | None = UNSET, limit: int | Unset = 100, offset: int | Unset = 0) -> HTTPValidationError | list[CheckResponse] | None:
        return await _list_checks.asyncio(client=self._client, status=status, sort_by=sort_by, order=order, user_id=user_id, org_id=org_id, org_ids=org_ids, project_id=project_id, limit=limit, offset=offset)

    async def refresh_check_slo(self, check_id: int, slo_id: int) -> HTTPValidationError | SLOStatusResponse | None:
        return await _refresh_check_slo.asyncio(client=self._client, check_id=check_id, slo_id=slo_id)

    async def remove_check(self, check_id: int) -> Any | HTTPValidationError | None:
        return await _remove_check.asyncio(client=self._client, check_id=check_id)

    async def remove_check_dependency(self, check_id: int, dep_id: int) -> Any | HTTPValidationError | None:
        return await _remove_check_dependency.asyncio(client=self._client, check_id=check_id, dep_id=dep_id)

    async def resolve_check_incident(self, check_id: int, log_id: int) -> Any | HTTPValidationError | None:
        return await _resolve_check_incident.asyncio(client=self._client, check_id=check_id, log_id=log_id)

    async def run_check_now(self, check_id: int) -> CheckRunNowResponse | HTTPValidationError | None:
        """Queue an immediate run. Raises RateLimitedError (retry_after) on 429."""
        return await _run_now.arun_check_now(self._client, check_id)

    async def send_test_alert(self, check_id: int, *, body: TestAlertRequest) -> Any | HTTPValidationError | None:
        return await _send_test_alert.asyncio(client=self._client, check_id=check_id, body=body)

    async def set_check_channels(self, check_id: int, *, body: CheckChannelAssignment) -> HTTPValidationError | list[NotificationChannelBrief] | None:
        return await _set_check_channels.asyncio(client=self._client, check_id=check_id, body=body)

    async def update_check(self, check_id: int, *, body: CheckUpdate) -> CheckResponse | HTTPValidationError | None:
        return await _update_check.asyncio(client=self._client, check_id=check_id, body=body)

    async def update_check_preferences(self, check_id: int, *, body: CheckPreferencesUpdate) -> Any | HTTPValidationError | None:
        return await _update_check_preferences.asyncio(client=self._client, check_id=check_id, body=body)

    async def update_check_provider_dependency(self, check_id: int, link_id: int, *, body: BodyUpdateCheckProviderDependencyApiChecksCheckIdProviderDependenciesLinkIdPut | Unset = UNSET) -> Any | HTTPValidationError | None:
        return await _update_check_provider_dependency.asyncio(client=self._client, check_id=check_id, link_id=link_id, body=body)

    async def update_check_slo(self, check_id: int, slo_id: int, *, body: SLOUpdate) -> HTTPValidationError | SLOResponse | None:
        return await _update_check_slo.asyncio(client=self._client, check_id=check_id, slo_id=slo_id, body=body)

    async def update_dns_hijack_alerts(self, check_id: int, *, body: DnsHijackAlertConfig) -> Any | HTTPValidationError | None:
        return await _update_dns_hijack_alerts.asyncio(client=self._client, check_id=check_id, body=body)

    async def update_dns_multi_record(self, check_id: int, *, body: DnsMultiRecordConfig) -> Any | HTTPValidationError | None:
        return await _update_dns_multi_record.asyncio(client=self._client, check_id=check_id, body=body)

    async def update_domain_alerts(self, check_id: int, *, domain_alert_enabled: bool, domain_alert_days: str | Unset = '30,14,7', domain_alert_channel_ids: str | Unset | None = UNSET) -> Any | HTTPValidationError | None:
        return await _update_domain_alerts.asyncio(client=self._client, check_id=check_id, domain_alert_enabled=domain_alert_enabled, domain_alert_days=domain_alert_days, domain_alert_channel_ids=domain_alert_channel_ids)

    async def update_ssl_alerts(self, check_id: int, *, ssl_alert_enabled: bool, ssl_alert_days: str | Unset = '30,14,3', ssl_alert_channel_ids: str | Unset | None = UNSET) -> Any | HTTPValidationError | None:
        return await _update_ssl_alerts.asyncio(client=self._client, check_id=check_id, ssl_alert_enabled=ssl_alert_enabled, ssl_alert_days=ssl_alert_days, ssl_alert_channel_ids=ssl_alert_channel_ids)

    async def wait_for_check_run(self, check_id: int, run_id: str, *, timeout: float = DEFAULT_WAIT_TIMEOUT, poll_interval: float = DEFAULT_POLL_INTERVAL) -> CheckRunResponse:
        """Poll a run (every poll_interval s, at least 3) until terminal; CheckRunWaitTimeout after `timeout` s."""
        return await _run_now.await_for_check_run(self._client, check_id, run_id, timeout=timeout, poll_interval=poll_interval)
