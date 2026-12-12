"""Contract and regression tests for the v0.1.0a11 fail-closed curated SDK."""
from __future__ import annotations

import json
import pathlib
import re

import httpx
import pytest

import syschecks
from syschecks import UNSET, SyschecksClient, SyschecksError, models


def _mock_client(handler) -> SyschecksClient:
    return SyschecksClient(
        base_url="https://api.example.com",
        token="pat_test_token",
        httpx_args={"transport": httpx.MockTransport(handler)},
    )


def test_maintenance_window_response_compat_alias():
    assert models.MaintenanceWindowResponse is models.MaintenanceWindowOut
    assert "MaintenanceWindowResponse" in models.__all__

    captured = {}

    def handler(req: httpx.Request) -> httpx.Response:
        captured["body"] = json.loads(req.content)
        return httpx.Response(
            200,
            json={
                "id": 11,
                "name": "deploy",
                "user_id": 1,
                "start_time": "2026-12-12T00:00:00Z",
                "end_time": "2026-12-12T01:00:00Z",
                "is_active": True,
                "show_on_status_page": True,
                "created_at": "2026-12-11T10:00:00Z",
                "updated_at": "2026-12-11T10:00:00Z",
            },
        )

    sc = _mock_client(handler)
    mw = sc.maintenance.create_maintenance_window(
        body=models.MaintenanceWindowCreate(
            name="deploy",
            start_time="2026-12-12T00:00:00Z",
            end_time="2026-12-12T01:00:00Z",
            show_on_status_page=True,
        )
    )
    assert captured["body"]["show_on_status_page"] is True
    assert isinstance(mw, models.MaintenanceWindowResponse)
    assert mw.id == 11
    assert mw.start_time == "2026-12-12T00:00:00Z"
    assert mw.show_on_status_page is True


def test_nullable_participant_user_id_and_rotation_fields():
    payload = {
        "id": 5,
        "name": "primary",
        "organization_id": 93,
        "created_by_id": 1,
        "is_active": True,
        "rotation_type": "weekly",
        "timezone": "UTC",
        "rotation_length": 2,
        "rotation_unit": "week",
        "rotation_start": "2026-12-01T09:00:00Z",
        "participants": [
            {"id": 1, "position": 0, "user_id": 10, "user_name": "Alice"},
            {
                "id": 2,
                "position": 1,
                "user_id": None,
                "pending": True,
                "pending_membership_id": 77,
                "invited_email": "bob@example.com",
            },
            {
                "id": 3,
                "position": 2,
                "pending": True,
                "pending_membership_id": 78,
            },
        ],
    }

    sc = _mock_client(lambda req: httpx.Response(200, json=payload))
    sched = sc.oncall.get_schedule(org_id=93, schedule_id=5)
    assert sched.rotation_length == 2
    assert sched.rotation_unit == "week"
    assert len(sched.participants) == 3
    assert sched.participants[0].user_id == 10
    assert sched.participants[1].user_id is None
    assert sched.participants[1].pending_membership_id == 77
    assert sched.participants[2].user_id in (None, UNSET)
    assert sched.participants[2].pending_membership_id == 78


def test_strict_playbook_create_payload():
    captured = {}

    def handler(req: httpx.Request) -> httpx.Response:
        captured["body"] = json.loads(req.content)
        return httpx.Response(
            201,
            json={
                "id": 9,
                "organization_id": 93,
                "name": "strict-pb",
                "description": None,
                "is_active": False,
                "trigger_type": "check_status_change",
                "trigger_conditions": {
                    "logic": "AND",
                    "conditions": [{"field": "status", "operator": "equals", "value": "DOWN"}],
                },
                "service_id": None,
                "suppress_default_notifications": False,
                "steps": [],
                "created_by_id": 1,
                "created_at": "2026-12-11T10:00:00Z",
                "updated_at": "2026-12-11T10:00:00Z",
            },
        )

    sc = _mock_client(handler)
    pb = sc.playbooks.create_playbook(
        org_id=93,
        body=models.PlaybookCreate(
            name="strict-pb",
            trigger_type="check_status_change",
            is_active=False,
            trigger_conditions=models.PlaybookConditions(
                logic=models.PlaybookConditionsLogic.AND,
                conditions=[
                    models.PlaybookCondition(
                        field="status",
                        operator=models.PlaybookConditionOperator.EQUALS,
                        value="DOWN",
                    )
                ],
            ),
        ),
    )
    assert captured["body"]["is_active"] is False
    assert captured["body"]["trigger_conditions"]["logic"] == "AND"
    assert pb.id == 9
    assert pb.is_active is False


def test_secret_serialization_unset_vs_none_vs_masked():
    # Omitted (UNSET) must not appear on the wire; explicit None sends null;
    # masked sentinel "******" survives intact when sent explicitly.
    omitted = models.CheckUpdate(name="keep-secret").to_dict()
    assert "auth_password" not in omitted
    assert "auth_bearer_token" not in omitted

    cleared = models.CheckUpdate(auth_password=None).to_dict()
    assert "auth_password" in cleared and cleared["auth_password"] is None

    masked = models.CheckUpdate(auth_password="******").to_dict()
    assert masked["auth_password"] == "******"


def test_check_bot_ua_status_page_integration_key_and_incidents():
    seen = []

    def handler(req: httpx.Request) -> httpx.Response:
        seen.append((req.method, str(req.url), json.loads(req.content) if req.content else None))
        if req.method == "POST" and req.url.path == "/api/checks/":
            return httpx.Response(
                200,
                json={
                    "id": 21,
                    "name": "bot-check",
                    "uuid": "11111111-1111-1111-1111-111111111111",
                    "status": "UP",
                    "bot_ua_comparison_enabled": True,
                    "bot_ua_interval": 600,
                    "created_at": "2026-12-11T10:00:00Z",
                    "updated_at": "2026-12-11T10:00:00Z",
                },
            )
        if req.method == "POST" and req.url.path == "/api/status-pages/":
            return httpx.Response(
                200,
                json={
                    "id": 31,
                    "name": "QA Status",
                    "slug": "qa-status",
                    "description": None,
                    "custom_domain": None,
                    "logo_url": None,
                    "check_ids": [],
                    "accent_color": "#10b981",
                    "theme": "dark",
                    "is_active": True,
                    "is_public": True,
                    "user_id": 1,
                    "created_at": "2026-12-11T10:00:00Z",
                    "updated_at": "2026-12-11T10:00:00Z",
                },
            )
        if req.method == "PATCH" and req.url.path == "/api/organizations/93/integration-keys/41":
            return httpx.Response(200, json={"id": 41, "alert_timeout_seconds": 3600})
        if req.method == "GET" and req.url.path == "/api/incidents":
            return httpx.Response(200, json={"incidents": []})
        if req.method == "PUT" and req.url.path == "/api/organizations/93/settings":
            return httpx.Response(
                200,
                json={
                    "id": 1,
                    "organization_id": 93,
                    "uptime_exclude_maintenance": True,
                    "slo_exclude_maintenance": False,
                    "created_at": "2026-12-11T10:00:00Z",
                    "updated_at": "2026-12-11T10:00:00Z",
                },
            )
        return httpx.Response(404)

    sc = _mock_client(handler)
    chk = sc.checks.create_new_check(
        body=models.CheckCreate(
            name="bot-check",
            project_id=93,
            bot_ua_comparison_enabled=True,
            bot_ua_interval=600,
            geo_excluded_locations=[3, 7],
        )
    )
    assert chk.bot_ua_comparison_enabled is True
    assert seen[0][2]["bot_ua_interval"] == 600
    assert seen[0][2]["geo_excluded_locations"] == [3, 7]
    assert "auth_password" not in seen[0][2]

    sp = sc.status_pages.create_status_page(
        body=models.StatusPageCreate(
            name="QA Status",
            slug="qa-status",
            organization_id=93,
            accent_color="#10b981",
            theme="dark",
        )
    )
    assert sp.accent_color == "#10b981"
    assert seen[1][2]["organization_id"] == 93

    sc.integration_keys.update_integration_key(
        org_id=93,
        key_id=41,
        body=models.IntegrationKeyUpdate(alert_timeout_seconds=3600),
    )
    assert seen[2][0] == "PATCH"
    assert seen[2][2]["alert_timeout_seconds"] == 3600

    sc.incidents.list_incidents(check_id=21)
    assert "check_id=21" in seen[3][1]

    settings = sc.organizations.update_organization_settings(
        org_id=93,
        body=models.OrganizationSettingsUpdate(
            uptime_exclude_maintenance=True,
            slo_exclude_maintenance=False,
        ),
    )
    assert settings.uptime_exclude_maintenance is True
    assert settings.slo_exclude_maintenance is False


def test_validation_422_and_unexpected_status_error():
    def handler(req: httpx.Request) -> httpx.Response:
        if req.url.path == "/api/maintenance/":
            return httpx.Response(
                422,
                json={
                    "detail": [
                        {
                            "loc": ["body", "start_time"],
                            "msg": "invalid datetime",
                            "type": "datetime_parsing",
                        }
                    ]
                },
            )
        return httpx.Response(403, json={"detail": "Insufficient permissions"})

    sc = _mock_client(handler)
    res = sc.maintenance.create_maintenance_window(
        body=models.MaintenanceWindowCreate(
            name="bad",
            start_time="nope",
            end_time="nope",
        )
    )
    assert isinstance(res, models.HTTPValidationError)
    assert res.detail[0].loc == ["body", "start_time"]
    assert res.detail[0].msg == "invalid datetime"
    assert res.detail[0].type_ == "datetime_parsing"

    with pytest.raises(SyschecksError) as exc_info:
        sc.organizations.get_organization_settings(org_id=1)
    assert exc_info.value.status_code == 403
    assert b"Insufficient permissions" in exc_info.value.content


def test_security_boundary_no_admin_models_or_forbidden_routes():
    forbidden_model_re = re.compile(r"^(Admin|BillingMode|CustomPrice|OrgPlanOverride)")
    leaked_models = [name for name in models.__all__ if forbidden_model_re.search(name)]
    assert not leaked_models, f"Forbidden models leaked into SDK: {leaked_models}"

    sc = SyschecksClient(base_url="https://api.example.com", token="test")
    assert not hasattr(sc, "metrics"), "metrics token-in-URL namespace must remain excluded"

    sdk_root = pathlib.Path(syschecks.__file__).resolve().parent / "_sdk"
    forbidden_paths = (
        "/api/admin/",
        "/api/status-pages/internal/",
        "/api/status-pages/public/",
        "/api/metrics/",
        "/imports/opsgenie",
    )
    leaked_routes = []
    for py_file in sdk_root.rglob("*.py"):
        text = py_file.read_text(encoding="utf-8")
        for fp in forbidden_paths:
            if fp in text:
                leaked_routes.append((str(py_file.relative_to(sdk_root)), fp))

    assert not leaked_routes, f"Forbidden routes found in generated SDK: {leaked_routes}"


def test_check_create_includes_escalation_policy_id():
    payload = models.CheckCreate(
        name="API Health",
        project_id=93,
        escalation_policy_id=42,
    )
    d = payload.to_dict()
    assert d["escalation_policy_id"] == 42

    parsed = models.CheckCreate.from_dict(d)
    assert parsed.escalation_policy_id == 42

    omitted = models.CheckCreate(name="No Policy", project_id=93).to_dict()
    assert "escalation_policy_id" not in omitted
