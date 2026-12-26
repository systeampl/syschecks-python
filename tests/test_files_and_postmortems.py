"""File endpoints return bytes, and the postmortem endpoints are wired."""
from __future__ import annotations

import asyncio
import json
import re
from pathlib import Path

import httpx
import pytest

from syschecks import AsyncSyschecksClient, SyschecksClient, models
from syschecks._sdk import api

PDF = b"%PDF-1.7 \xff\x00 body"


def _options(handler) -> dict:
    return {
        "base_url": "https://api.example.com",
        "token": "pat_test_token",
        "httpx_args": {"transport": httpx.MockTransport(handler)},
    }


def _file(content_type: str):
    return lambda request: httpx.Response(200, content=PDF, headers={"content-type": content_type})


@pytest.mark.parametrize(
    "call",
    [
        lambda sc: sc.postmortems.export_postmortem(1, 2, format_="pdf"),
        lambda sc: sc.reports.download_report("00000000-0000-0000-0000-000000000001"),
        lambda sc: sc.war_rooms.download_attachment(1, 2, 3),
        lambda sc: sc.organizations.export_organization_audit_logs(1),
        lambda sc: sc.checks.export_check_logs_csv(1),
        lambda sc: sc.checks.export_check_incidents_csv(1),
    ],
)
@pytest.mark.parametrize(
    "content_type",
    ["application/pdf", "text/csv; charset=utf-8", 'application/octet-stream; name="config.json"'],
)
def test_a_file_is_returned_as_bytes(call, content_type):
    assert call(SyschecksClient(**_options(_file(content_type)))) == PDF


def test_a_file_is_returned_as_bytes_async():
    sc = AsyncSyschecksClient(**_options(_file("application/pdf")))
    assert asyncio.run(sc.postmortems.export_postmortem(1, 2, format_="pdf")) == PDF


def test_no_untyped_endpoint_parses_the_answer_as_json_unseen():
    for path in Path(api.__path__[0]).rglob("*.py"):
        assert not re.search(r"(response_\d+) = response\.json\(\)\n\s+return \1\n", path.read_text()), path


def test_postmortem_review_publication_and_jira_calls():
    seen = []

    def handler(request: httpx.Request) -> httpx.Response:
        body = json.loads(request.content) if request.content else None
        seen.append((request.method, request.url.path, dict(request.url.params), body))
        return httpx.Response(200, json={"ok": True})

    sc = SyschecksClient(**_options(handler))
    base = "/api/organizations/1/postmortems/2"
    assert sc.postmortems.request_review(1, 2, body=models.ReviewRequest(user_ids=[7])) == {"ok": True}
    sc.postmortems.set_approval(1, 2, body=models.ApprovalIn(approved=True))
    sc.postmortems.publish_on_status_page(1, 2, 3, body=models.PublishRequest(notify_subscribers=False))
    sc.postmortems.customer_preview(1, 2)
    sc.postmortems.export_postmortem(1, 2, format_="md", audience=models.ExportPostmortemAudience.CUSTOMER)
    sc.action_items.create_jira_ticket(1, 9, body=models.JiraTicketCreate(channel_id=4))
    assert [(method, path) for method, path, _, _ in seen] == [
        ("POST", f"{base}/review"),
        ("PUT", f"{base}/review"),
        ("PUT", f"{base}/status-pages/3"),
        ("GET", f"{base}/customer-preview"),
        ("GET", f"{base}/export"),
        ("POST", "/api/organizations/1/action-items/9/jira"),
    ]
    assert seen[0][3]["user_ids"] == [7]
    assert seen[4][2] == {"format": "md", "audience": "customer"}
