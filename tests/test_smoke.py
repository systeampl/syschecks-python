"""Structural smoke tests: the generated public surface must import and stay
wired. No network -- a broken regeneration fails CI instead of shipping.
"""
import inspect

import syschecks
from syschecks import (
    AsyncSyschecksClient,
    Response,
    SyschecksError,
    SyschecksClient,
    UNSET,
    Unset,
)

EXPECTED_NAMESPACES = 23


def _client():
    return SyschecksClient(base_url="https://api.example.com", token="test")


def _async_client():
    return AsyncSyschecksClient(base_url="https://api.example.com", token="test")


def _namespaces(client):
    return [a for a in dir(client) if not a.startswith("_")]


def test_public_exports_present():
    for name in ("SyschecksClient", "AsyncSyschecksClient", "SyschecksError",
                 "Response", "UNSET", "Unset", "__version__"):
        assert hasattr(syschecks, name), name
    assert isinstance(syschecks.__version__, str)


def test_error_type_is_an_exception():
    assert issubclass(SyschecksError, Exception)


def test_public_model_import_path():
    # README promises `from syschecks.models import ...`; keep it honest.
    from syschecks.models import CheckCreate, CheckResponse

    assert CheckCreate.__name__ == "CheckCreate"
    assert CheckResponse.__name__ == "CheckResponse"


def test_sync_client_constructs_and_exposes_namespaces():
    sc = _client()
    ns = _namespaces(sc)
    assert {"checks", "incidents", "oncall", "playbooks", "war_rooms", "integration_keys"} <= set(ns)
    assert len(ns) == EXPECTED_NAMESPACES
    # errors raise by default -- not silently swallowed
    assert sc._client.raise_on_unexpected_status is True


def test_async_client_mirrors_sync_and_methods_are_coroutines():
    sc, asc = _client(), _async_client()
    assert _namespaces(sc) == _namespaces(asc)
    assert inspect.iscoroutinefunction(asc.checks.create_new_check)
    assert not inspect.iscoroutinefunction(sc.checks.create_new_check)


def test_every_method_has_a_resolvable_signature():
    broken = []
    for client in (_client(), _async_client()):
        for ns in _namespaces(client):
            res = getattr(client, ns)
            for m in (x for x in dir(res) if not x.startswith("_")):
                try:
                    inspect.signature(getattr(res, m))
                except Exception as exc:  # pragma: no cover
                    broken.append(f"{type(client).__name__}.{ns}.{m}: {exc}")
    assert not broken, broken


def test_sse_stream_parses_frames_and_skips_heartbeats():
    from syschecks._streaming import stream_events

    class _Resp:
        def raise_for_status(self):
            pass

        def iter_lines(self):
            return iter(['data: {"n": 1}', "", ": ping", "data: raw", ""])

        def __enter__(self):
            return self

        def __exit__(self, *a):
            return False

    class _Httpx:
        def stream(self, *a, **k):
            return _Resp()

    class _Client:
        def get_httpx_client(self):
            return _Httpx()

    assert list(stream_events(_Client())) == [{"n": 1}, "raw"]


def test_events_resource_exposes_stream():
    sc, asc = _client(), _async_client()
    assert hasattr(sc.events, "event_stream")
    assert hasattr(asc.events, "event_stream")


def test_fluent_signatures_are_typed_not_varargs():
    sc = _client()
    sig = inspect.signature(sc.checks.create_new_check)
    assert "client" not in sig.parameters  # injected, not a caller concern
    assert "body" in sig.parameters
    kinds = {p.kind for p in sig.parameters.values()}
    assert inspect.Parameter.VAR_KEYWORD not in kinds


def test_check_models_carry_selector_content_match_fields():
    # DOM assertions: a field the generator never emitted is dropped silently on
    # serialization, so assert it survives to_dict() rather than just existing.
    from syschecks.models import CheckCreate, CheckResponse, CheckUpdate

    payload = CheckCreate(
        name="canonical",
        project_id=1,
        content_match_selector="link[rel=canonical]",
        content_match_extract="attribute",
        content_match_attribute="href",
        content_match_type="equals",
    ).to_dict()
    assert payload["content_match_selector"] == "link[rel=canonical]"
    assert payload["content_match_extract"] == "attribute"
    assert payload["content_match_attribute"] == "href"
    assert payload["content_match_type"] == "equals"

    for model in (CheckUpdate, CheckResponse):
        fields = inspect.signature(model.__init__).parameters
        for field in ("content_match_selector", "content_match_extract",
                      "content_match_attribute"):
            assert field in fields, f"{model.__name__} is missing {field}"


def test_check_create_leaves_unset_geo_monitoring_to_the_server():
    # Unset geo_monitoring_enabled must not be serialised: the server then applies the
    # same per-type default as the web UI (Terraform, Ansible and Salt do the same).
    from syschecks.models import CheckCreate

    body = CheckCreate(name="c", project_id=1, type_="uptime").to_dict()
    assert "geo_monitoring_enabled" not in body

    body = CheckCreate(name="c", project_id=1, type_="uptime", geo_monitoring_enabled=False).to_dict()
    assert body["geo_monitoring_enabled"] is False
