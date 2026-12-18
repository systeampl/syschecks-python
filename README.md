# syschecks — Python SDK

[![PyPI version](https://img.shields.io/pypi/v/syschecks.svg)](https://pypi.org/project/syschecks/)
[![Python versions](https://img.shields.io/pypi/pyversions/syschecks.svg)](https://pypi.org/project/syschecks/)
[![License: MIT](https://img.shields.io/pypi/l/syschecks.svg)](https://github.com/systeampl/syschecks-python/blob/main/LICENSE)

Official Python client for the [Syschecks](https://syschecks.com) API — monitoring,
incidents, on-call, status pages, playbooks and more. Fully typed, sync **and** async.

```bash
pip install syschecks
```

## Usage

```python
from syschecks import SyschecksClient
from syschecks.models import CheckCreate

sc = SyschecksClient(base_url="https://syschecks.com", token="pat_...")

checks = sc.checks.list_checks()
check = sc.checks.create_new_check(body=CheckCreate(name="api-prod", ...))
sc.incidents.list_incidents()
sc.oncall.get_schedule(schedule_id=3)
sc.playbooks.create_playbook(org_id=1, body=...)
```

Every endpoint is a method on its resource namespace (`sc.<resource>.<operation>()`),
mirroring Stripe-style SDKs. Path parameters are positional, request
bodies and query filters are keyword arguments — all fully typed with autocomplete.

### Async

```python
from syschecks import AsyncSyschecksClient

async with AsyncSyschecksClient(base_url="https://syschecks.com", token="pat_...") as sc:
    checks = await sc.checks.list_checks()
```

### Errors

Unexpected HTTP statuses raise `SyschecksError`:

```python
from syschecks import SyschecksError

try:
    sc.checks.get_check_details(check_id=999999)
except SyschecksError as exc:
    print(exc.status_code)
```

Pass `raise_on_unexpected_status=False` to opt out, or `timeout=` / `httpx_args=`
to tune the underlying transport.

## Architecture

This SDK is **generated** from the curated OpenAPI spec (the source of truth):

- `syschecks/_sdk/` — typed HTTP core + models, produced by
  [`openapi-python-client`](https://github.com/openapi-generators/openapi-python-client).
- `syschecks/resources/` — the fluent facade (`Checks` / `AsyncChecks`, …), generated
  by `scripts/gen_facade.py`, each method delegating to the core with `client` injected.
- `syschecks/client.py` — `SyschecksClient` / `AsyncSyschecksClient`, wiring the namespaces.
- `syschecks/models.py` — the public request/response model surface.

Nothing under `syschecks/` is hand-edited. Regenerate after a spec change:

```bash
./scripts/generate.sh            # uses ../healtchecks/tools/openapi/syschecks-openapi.json
./scripts/generate.sh path/to/spec.json
```

### Streaming events

The `/api/events` SSE stream is exposed as an iterator — sync and async:

```python
for event in sc.events.event_stream():
    print(event)

async for event in asc.events.event_stream():
    print(event)
```

## Stability

`0.x` releases are alpha: the surface may change before `1.0`.

## Learn more

[SysChecks](https://syschecks.com) is uptime monitoring, status pages and on-call in one platform.

- [SysChecks SDK documentation (Python, Go)](https://syschecks.com/docs/sdk)
- [API reference](https://syschecks.com/docs/api)
- [Uptime and API monitoring from 17 locations](https://syschecks.com/features/multi-location-monitoring)
- [Status pages](https://syschecks.com/features/status-pages)
- [On-call, escalations and incident management](https://syschecks.com/features/incident-management)
- [SLA / SLO reporting](https://syschecks.com/docs/sla-slo)
- [AI model deprecation and shutdown dates](https://syschecks.com/ai-model-shutdowns)
- [Pricing](https://syschecks.com/pricing)

## Development

```bash
python -m pytest tests/       # structural smoke tests (no network)
```
