# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/), and versions are `0.x`:
the public surface may still change before `1.0`.

## [Unreleased]

## [0.2.0] - 2026-12-26

### Added
- Postmortems: review before publishing (`request_review`, `get_review`, `set_approval`,
  `add_comment`, `delete_comment`, `remove_reviewer`), publishing on a status page
  (`publish_on_status_page`, `list_publications`, `remove_from_status_page`), `customer_preview`,
  and `export_postmortem(..., audience=ExportPostmortemAudience.CUSTOMER)`.
- `action_items.create_jira_ticket` creates a Jira ticket from an action item.
- `status_pages.get_private_postmortems` and `get_private_postmortem`.
- `organizations.list_org_agent_registration_tokens` and `revoke_org_agent_registration_token`.
- `checks.list_checks` and the check, cover request, project and service models have the fields the
  server added since 0.1.0.

### Fixed
- File downloads return `bytes`. The postmortem export (PDF, Markdown), the report download, war
  room attachments and the CSV exports (check logs, check incidents, audit log) raised
  `JSONDecodeError`, because the answer was parsed as JSON.

## [0.1.0] - 2026-12-23

First release without a pre-release tag: `pip install syschecks` installs it without `--pre`.
The code and the public API are the same as 0.1.0a15. The package classifier moves from Alpha to
Beta.

## [0.1.0a15] - 2026-12-21

### Added
- **Run Now helpers** (`sc.checks`, sync and async):
  - `run_check_now(check_id)` returns the queued run (`CheckRunNowResponse`), now with
    `locations` (how many geo locations or private agents will run it; `None` for checks the
    server runs itself).
  - `get_check_run(check_id, run_id)` reads the run.
  - `wait_for_check_run(check_id, run_id, *, timeout=240, poll_interval=3)` polls until
    `succeeded`, `failed` or `timeout`; raises `CheckRunWaitTimeout` (a `TimeoutError` with the
    last `run`) when the run is still pending after `timeout` seconds. `poll_interval` has a floor
    of 3 s (`MIN_POLL_INTERVAL`; the status endpoint allows 30 requests a minute); a poll that gets
    HTTP 429 waits `Retry-After` and keeps polling until the timeout.
- `RateLimitedError` (subclass of `SyschecksError`, exported from `syschecks`): raised on HTTP 429
  by these methods, with `retry_after` (seconds, from `Retry-After`) and the server's `detail`.
  Covers the per-check cooldown, a pending run, and the per-user (5/min) and per-organization
  (30/min) Run Now limits. Hand-written in `syschecks/_run_now.py` and wired in by
  `scripts/gen_facade.py`, so regeneration keeps it.

### Changed
- Regenerated from the curated OpenAPI spec on `pawel-cygal/healtchecks` main
  (`tools/openapi/syschecks-openapi.json`, after PR #599). Besides Run Now this brings:
  - `cloud_status.get_cloud_status_history(provider, days=30)` with `CloudStatusHistoryResponse`,
    `CloudStatusEvent`, `CloudStatusIncidentRef`.
  - `organizations.remove_member` / `update_member_role`: optional `force` (superadmin only).
  - `UserResponse.has_password_login`.
  - `created_by_id` is optional/nullable on `PlaybookResponse`, `TeamResponse`,
    `TeamDetailResponse`, `TeamWithCountsResponse`, `OncallScheduleResponse`,
    `OncallScheduleOverrideResponse`.
  - Report `period` is now an enum: `ReportGenerateRequestPeriod`, `ScheduledReportCreatePeriod`,
    `ScheduledReportUpdatePeriodType0` (`24h`, `7d`, `30d`, `90d`). Pass the enum member (for
    example `ReportGenerateRequestPeriod("7d")`); a plain string is no longer accepted there.

### Fixed
- `run_check_now` no longer returns `None` on HTTP 429 (the generated code does once the spec
  documents the 429), and `get_check_run` keeps the `Retry-After` value on 429.

## [0.1.0a14] - 2026-12-15

Regenerated from the curated OpenAPI spec of `pawel-cygal/healtchecks` PR #416 rebased on main
(`healtchecks/tools/openapi/syschecks-openapi.json`, `curated_sha256: c45c5ccc6a56f29067debd7c7725f99f9c64a2dcd9bde035b28aee3194c5e198`).
It equals main's spec plus `CheckStatus.UNKNOWN`. Release this before the server can return
`UNKNOWN` (backend flag `AGENT_UNKNOWN_STATUS_ENABLED`, default off).

### Fixed
- **Enum values added by the server no longer raise.** 0.1.0a13 parsed every enum strictly, so a
  check or check log with a status it did not know (for example `UNKNOWN`), or an organization on
  the new `SCALE` plan, failed with `ValueError` in `from_dict`. Every generated string enum now
  has a tolerant `_missing_`: an unknown value becomes a pseudo-member of the enum (`name` and
  `value` are the received string, it compares equal to that string, the same value always gives
  the same object, and it is not listed by iteration or `__members__`). The behaviour comes from
  the generator template `scripts/templates/str_enum.py.jinja`, so regeneration keeps it. A
  side effect: constructing an enum from an unknown string yourself no longer raises either; the
  server still validates request values.

### Added
- `CheckStatus.UNKNOWN`: a check that runs only on private agents with no fresh result for more
  than 3x its interval (grey "no data"; left out of uptime and SLA).
- `PlanType.SCALE`.
- `checks.get_check_run(check_id, run_id)` (`GET /api/checks/{check_id}/runs/{run_id}`) with
  `CheckRunResponse`, `CheckRunResponseStatus`, `CheckRunResult`.
- `CheckResponse`: `badge_id`, `effective_interval`, `interval_clamped`, `escalation_policy_name`,
  `paused_reason`.
- `ComponentCreate` / `ComponentEdit`: `show_incident_history`.
- `StatusPageCreate` / `StatusPageUpdate` / `StatusPageResponse`: `inbound_integration_ids`,
  `support_label`, `support_url`.
- `SloResponse.meets_target`.
- `notification_channels.update_channel` / `delete_channel`: optional `acknowledge_zero_routes`
  query parameter.

### Changed
- `checks.run_check_now` returns a typed `CheckRunNowResponse` (with `run_id` and
  `CheckRunNowResponseStatus`) instead of the raw JSON `dict`. Read `resp.run_id` instead of
  `resp["run_id"]`.
- Generated models import `Self` from `typing` instead of `typing_extensions` (Python >= 3.11 is
  already required; no behaviour change).

## [0.1.0a13] - 2026-12-12

Regenerated `CheckCreate` from the fail-closed curated OpenAPI spec (`healtchecks/tools/openapi/syschecks-openapi.json`, `backend_source_sha: c517771afda6a14301eb6e105db057afb4fbc66e`, `curated_sha256: 6296a0c86cc5d24488456d9921aefa1b6fff31fbcb6fabdc1108521ce2569d45`).

### Added
- `CheckCreate.escalation_policy_id` (`int | None | Unset`) so checks can be assigned an active organization escalation policy at creation time (`POST /api/checks/`).

## [0.1.0a12] - 2026-12-11

### Fixed
- Updated `README.md`, `syschecks/client.py` docstrings, and `scripts/gen_facade.py` to use the canonical `https://syschecks.com` API root and `pat_...` personal access token prefix instead of the non-existent `api` subdomain and `sk` prefix.
- Added a unit test (`tests/test_doc_hygiene.py`) and CI guard that fail if the non-existent `api` subdomain or `sk` token prefix reappears in repository files.

## [0.1.0a11] - 2026-12-11

Regenerated from the fail-closed curated OpenAPI spec (`healtchecks/tools/openapi/syschecks-openapi.json`, `backend_source_sha: 092977b31a4501727e6a0468b49be86a3de856b4`, `curated_sha256: 23378ac9c04f8eb9bdc664a21b3e1895aa75919660165f460d9b219628104c7a`).

### Breaking Changes
- **Minimum Python version raised to `>=3.11`:** Dropped EOL Python 3.9 (EOL October 2025) and EOL Python 3.10 (EOL October 2026) so the package supports only actively maintained CPython releases (`3.11`-`3.14`). Declared direct `typing-extensions>=4.0` dependency (used by generated models) and added a CI matrix testing built wheels on Python `3.11`, `3.12`, `3.13`, and `3.14`.
- **Removed non-SDK / internal / public-web / credential-minting surfaces** under the fail-closed curation policy:
  - Removed the `metrics` namespace (`GET /api/metrics/{metrics_key}` token-in-URL and project metrics-key management).
  - Removed `profile.update_password`, `checks.rotate_check_uuid`, `notification_channels.rotate_webhook_secret`, `notification_channels.test_smtp_connection`, `organizations` PAT token/invitation/import/export/transfer routes, `incidents` token-in-URL ACK routes, `postmortems` public share routes, and anonymous `/api/status-pages/public/*` / `by-domain` routes.
- **Renamed schema:** `MaintenanceWindowResponse` was renamed to `MaintenanceWindowOut` by the backend. A deprecated alias `syschecks.models.MaintenanceWindowResponse = MaintenanceWindowOut` is kept for source compatibility.
- **Strict playbook schemas:** `PlaybookCreate` and `PlaybookUpdate` now use typed `PlaybookConditions` (`{logic, conditions}` with `PlaybookConditionOperator`) instead of untyped dicts, and the backend rejects unknown keys (`additionalProperties: false`).
- **Nullable on-call participant `user_id`:** `ParticipantSchema.user_id`, `OncallScheduleParticipantResponse.user_id`, and `OncallScheduleLayerParticipantResponse.user_id` are now `int | None` to represent pending invited members (`pending_membership_id`).
- **Updated return type:** `contact_methods.create_contact_method` now returns `ContactMethodCreatedResponse` (which includes `verification_sent`) instead of `ContactMethodResponse`. Update type annotations or `isinstance(..., ContactMethodResponse)` checks to `ContactMethodCreatedResponse` (all base contact-method fields are preserved).
- **Updated query parameters:** `status_pages.get_domain_status`, `status_pages.verify_custom_domain`, `war_rooms.test_warroom_bot`, and `incidents.list_incidents` accept new optional query parameters (`check_live`, `provider`, `check_id`).

### Changed
- `CheckCreate.geo_monitoring_enabled` is no longer sent as `false` when you leave it
  unset. The server then applies the same per-type default as the web UI (geo on for
  network checks, off for heartbeat/mail/ping/database and private-agent checks), like
  the Terraform, Ansible and Salt integrations. Pass `False` to keep the old behaviour.

### Added
- `CheckCreate` / `CheckUpdate` / `CheckResponse`: `bot_ua_comparison_enabled`, `bot_ua_interval`, `geo_excluded_locations` (now also on create), plus `checks.bulk_check_action`, `get_check_heatmap`, `get_region_percentiles`, `get_check_agent_events`, `get_ping_source`, `get_status_grid`.
- `StatusPageCreate` / `StatusPageUpdate` / `StatusPageResponse`: `organization_id` (on create), `accent_color`, `theme`, `custom_domain_warning`, optional `check_ids`, plus Status Pages v2 components, component groups, incidents, maintenance announcements, and chat subscribers.
- `OrganizationSettingsResponse` / `OrganizationSettingsUpdate`: `uptime_exclude_maintenance`, `slo_exclude_maintenance`, `warroom_jitsi_base_url`, `warroom_msteams_organizer_user_id`.
- `EscalationPolicy*`: `reminder_interval_minutes`.
- `MaintenanceWindowCreate` / `Update` / `Out`: `show_on_status_page`, `managed_by_status_page_id`.
- `Schedule*` / `Layer*`: `rotation_start`, `rotation_end`, `rotation_length`, `rotation_unit`, `pending_membership_id`.
- `integration_keys.update_integration_key` (`PATCH`) and `alert_timeout_seconds`.
- `PlaybookCreate.is_active`.

## [0.1.0a10] - 2026-09-05

### Added
- Selector-scoped content matching (DOM assertions) on `CheckCreate`, `CheckUpdate`
  and `CheckResponse`: `content_match_selector`, `content_match_extract`,
  `content_match_attribute`. `content_match_type` also accepts `equals`, `exists`
  and `not_exists`, which require a selector (enforced by the API).
- `sc.checks.acknowledge_check_slo(...)` for the SLO budget-alert acknowledgement.

### Changed
- `scripts/generate.sh` pins openapi-python-client to 0.29.0. 0.29.1 emits
  `StrEnum`, which requires Python 3.11 and would break the declared 3.9 floor.

## [0.1.0a9] - 2026-08-13

### Added
- Content monitoring fields: `content_change_enabled`, `content_change_severity`,
  `content_ignore_patterns`, `geo_content_consistency_enabled`.

### Changed
- `sc.checks.list_checks(...)` returns parsed `CheckResponse` models instead of raw JSON.

## [0.1.0a8] - 2026-08-02

### Fixed
- Numeric fields de-serialize at full precision (spec now uses double, not float).

## [0.1.0a7] - 2026-07-28

### Fixed
- Timestamps typed as `str` (API serializes tz-naive datetimes); regenerated core.

## [0.1.0a6] - 2026-07-28

### Changed
- `sc.organizations.create_org_agent_registration_token(...)` now returns a typed
  `AgentRegistrationTokenResponse` instead of a raw `Any`.

## [0.1.0a5] - 2026-07-27

### Changed
- Seven resources now return typed responses instead of a raw `Any`, after the
  backend gained OpenAPI 200/201 schemas for them: teams, services, on-call
  (escalation policies + schedules), playbooks, lifecycle watches and check SLOs.
  E.g. `sc.teams.get_team(...)` → `TeamDetailResponse`. Regenerated core.

## [0.1.0a4] - 2026-07-27

### Added
- `sc.integration_keys` — inbound integration key management (`create_integration_key`,
  `list_integration_keys`, `revoke_integration_key`). This customer-managed resource
  was previously excluded from the client spec by mistake; it is now covered, restoring
  full parity with the Go SDK.

## [0.1.0a3] - 2026-07-25

### Added
- SSE streaming: `sc.events.event_stream()` (sync) and `await`-able async
  iterator on `AsyncSyschecksClient`.
- Real typed models for 5 endpoints that previously returned a raw `Response`
  (`get_slo_summary`, `list_cloud_statuses`, `get_early_warnings`,
  `list_lifecycle_events`, `get_lifecycle_catalogue`) — via backend `responses=`
  schemas (documentation only, runtime output unchanged).

### Removed
- Internal endpoints that had leaked into the client surface: the
  `/internal/` status-page routes and the internal SSE metrics/stats streams.

## [0.1.0a2] - 2026-07-24

### Added
- `AsyncSyschecksClient` — every resource method is awaitable; usable as an
  async context manager.
- Public model surface: `from syschecks.models import ...` (no more reaching
  into the private `_sdk`).
- `SyschecksError` and `raise_on_unexpected_status=True` by default — unexpected
  HTTP statuses raise instead of returning `None`.
- `syschecks.__version__`, resolved from installed package metadata.

### Changed
- README documents async usage, error handling and badges.

## [0.1.0a1] - 2026-07-24

### Added
- Initial alpha: fluent, typed `SyschecksClient` generated from the curated
  OpenAPI spec — 22 resource namespaces, 273 methods.
- Reproducible generation pipeline (`scripts/generate.sh`).
- Publishing via PyPI Trusted Publishing (OIDC).

[0.1.0a3]: https://github.com/systeampl/syschecks-python/releases/tag/v0.1.0a3
[0.1.0a2]: https://github.com/systeampl/syschecks-python/releases/tag/v0.1.0a2
[0.1.0a1]: https://github.com/systeampl/syschecks-python/releases/tag/v0.1.0a1
