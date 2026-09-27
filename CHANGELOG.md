# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/), and versions are alpha (`0.x`):
the public surface may change before `1.0`.

## [Unreleased]

### Changed
- `CheckCreate.geo_monitoring_enabled` is no longer sent as `false` when you leave it
  unset. The server then applies the same per-type default as the web UI (geo on for
  network checks, off for heartbeat/mail/ping/database and private-agent checks), like
  the Terraform, Ansible and Salt integrations. Pass `False` to keep the old behaviour.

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
