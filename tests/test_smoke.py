"""Smoke tests: the generated surface must import and stay wired.

These do not hit the network -- they assert the facade is structurally sound so
a broken regeneration fails CI instead of shipping.
"""
import inspect

from syschecks import SyschecksClient


def _client():
    return SyschecksClient(base_url="https://api.example.com", token="test")


def test_client_constructs_and_exposes_namespaces():
    sc = _client()
    namespaces = [a for a in dir(sc) if not a.startswith("_")]
    # every curated resource group must be present
    assert {"checks", "incidents", "oncall", "playbooks", "war_rooms"} <= set(namespaces)
    assert len(namespaces) == 22


def test_every_method_has_a_resolvable_signature():
    sc = _client()
    broken = []
    for ns in (a for a in dir(sc) if not a.startswith("_")):
        res = getattr(sc, ns)
        for m in (x for x in dir(res) if not x.startswith("_")):
            try:
                inspect.signature(getattr(res, m))
            except Exception as exc:  # pragma: no cover
                broken.append(f"{ns}.{m}: {exc}")
    assert not broken, broken


def test_fluent_method_signatures_are_typed_not_varargs():
    sc = _client()
    sig = inspect.signature(sc.checks.create_new_check)
    # client is injected, not a caller param; body is typed
    assert "client" not in sig.parameters
    assert "body" in sig.parameters
    # not a *args/**kwargs passthrough
    kinds = {p.kind for p in sig.parameters.values()}
    assert inspect.Parameter.VAR_KEYWORD not in kinds
