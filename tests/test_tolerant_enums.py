"""Enum values the server adds after a release must not break parsing (0.1.0a14).

Every generated str enum gets a tolerant ``_missing_`` from scripts/templates/str_enum.py.jinja:
an unknown value becomes a pseudo-member instead of raising ValueError.
"""
from __future__ import annotations

import enum
import inspect

import httpx
import pytest

from syschecks import SyschecksClient, models
from syschecks._sdk import models as sdk_models


def _mock_client(handler) -> SyschecksClient:
    return SyschecksClient(
        base_url="https://api.example.com",
        token="pat_test_token",
        httpx_args={"transport": httpx.MockTransport(handler)},
    )


def _check(status: str) -> dict:
    return {
        "id": 1,
        "uuid": "00000000-0000-0000-0000-000000000001",
        "name": "api",
        "status": status,
        "created_at": "2026-12-15T10:00:00Z",
        "updated_at": "2026-12-15T10:00:00Z",
    }


def _log(status_old: str, status_new: str) -> dict:
    return {
        "id": 5,
        "check_id": 1,
        "status_old": status_old,
        "status_new": status_new,
        "timestamp": "2026-12-15T10:00:00Z",
    }


def test_check_status_has_unknown():
    assert models.CheckStatus.UNKNOWN.value == "UNKNOWN"
    assert models.CheckStatus("UNKNOWN") is models.CheckStatus.UNKNOWN


@pytest.mark.parametrize("status", ["UNKNOWN", "SOMETHING_NEW"])
def test_check_and_log_parse_new_statuses(status):
    check = models.CheckResponse.from_dict(_check(status))
    assert check.status == status
    assert isinstance(check.status, models.CheckStatus)
    assert str(check.status) == status
    assert check.to_dict()["status"] == status

    log = models.CheckLogResponse.from_dict(_log("UP", status))
    assert log.status_old is models.CheckStatus.UP
    assert log.status_new == status
    log = models.CheckLogResponse.from_dict(_log(status, "DOWN"))
    assert log.status_old == status and log.status_new is models.CheckStatus.DOWN


def test_future_value_is_one_cached_pseudo_member_not_a_listed_one():
    first = models.CheckStatus("SOMETHING_NEW_2")
    assert models.CheckStatus("SOMETHING_NEW_2") is first
    assert first.name == "SOMETHING_NEW_2" and first.value == "SOMETHING_NEW_2"
    assert "SOMETHING_NEW_2" not in models.CheckStatus.__members__
    assert first not in list(models.CheckStatus)


def test_non_string_value_still_raises():
    with pytest.raises(ValueError):
        models.CheckStatus(5)


def test_every_generated_str_enum_is_tolerant():
    enums = [
        obj
        for _, obj in inspect.getmembers(sdk_models, inspect.isclass)
        if issubclass(obj, enum.Enum) and issubclass(obj, str)
    ]
    assert models.CheckStatus in enums and models.PlanType in enums
    for cls in enums:
        assert cls("SOMETHING_NEW").value == "SOMETHING_NEW", cls


def test_client_lists_checks_and_logs_with_unknown_and_future_statuses():
    def handler(req: httpx.Request) -> httpx.Response:
        if req.url.path == "/api/checks/":
            return httpx.Response(200, json=[_check("UNKNOWN"), _check("SOMETHING_NEW")])
        if req.url.path == "/api/checks/1/logs":
            return httpx.Response(
                200,
                json={
                    "items": [_log("UP", "UNKNOWN"), _log("UNKNOWN", "SOMETHING_NEW")],
                    "total": 2,
                    "limit": 100,
                    "offset": 0,
                    "has_more": False,
                },
            )
        return httpx.Response(404, json={"detail": "not found"})

    sc = _mock_client(handler)
    checks = sc.checks.list_checks()
    assert [c.status for c in checks] == ["UNKNOWN", "SOMETHING_NEW"]
    assert checks[0].status is models.CheckStatus.UNKNOWN

    page = sc.checks.get_check_logs(1)
    assert [(log.status_old, log.status_new) for log in page.items] == [
        ("UP", "UNKNOWN"),
        ("UNKNOWN", "SOMETHING_NEW"),
    ]
