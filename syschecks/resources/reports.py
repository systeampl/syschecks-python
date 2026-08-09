"""Auto-generated resource facade. Do not edit by hand."""
from __future__ import annotations

from syschecks._sdk.models.http_validation_error import HTTPValidationError
from syschecks._sdk.models.report_generate_request import ReportGenerateRequest
from syschecks._sdk.models.report_response import ReportResponse
from syschecks._sdk.models.report_status_response import ReportStatusResponse
from syschecks._sdk.models.scheduled_report_create import ScheduledReportCreate
from syschecks._sdk.models.scheduled_report_response import ScheduledReportResponse
from syschecks._sdk.models.scheduled_report_update import ScheduledReportUpdate
from syschecks._sdk.types import UNSET
from syschecks._sdk.types import Unset
from typing import Any
from .._sdk.api.reports import create_scheduled_report as _create_scheduled_report
from .._sdk.api.reports import delete_report as _delete_report
from .._sdk.api.reports import delete_scheduled_report as _delete_scheduled_report
from .._sdk.api.reports import download_report as _download_report
from .._sdk.api.reports import generate_report as _generate_report
from .._sdk.api.reports import get_report_status as _get_report_status
from .._sdk.api.reports import list_reports as _list_reports
from .._sdk.api.reports import list_scheduled_reports as _list_scheduled_reports
from .._sdk.api.reports import send_scheduled_report_now_endpoint as _send_scheduled_report_now_endpoint
from .._sdk.api.reports import update_scheduled_report as _update_scheduled_report


class Reports:
    def __init__(self, client) -> None:
        self._client = client

    def create_scheduled_report(self, *, body: ScheduledReportCreate) -> HTTPValidationError | ScheduledReportResponse | None:
        return _create_scheduled_report.sync(client=self._client, body=body)

    def delete_report(self, report_uuid: str) -> Any | HTTPValidationError | None:
        return _delete_report.sync(client=self._client, report_uuid=report_uuid)

    def delete_scheduled_report(self, report_id: int) -> Any | HTTPValidationError | None:
        return _delete_scheduled_report.sync(client=self._client, report_id=report_id)

    def download_report(self, report_uuid: str) -> Any | HTTPValidationError | None:
        return _download_report.sync(client=self._client, report_uuid=report_uuid)

    def generate_report(self, *, body: ReportGenerateRequest) -> Any | HTTPValidationError | None:
        return _generate_report.sync(client=self._client, body=body)

    def get_report_status(self, report_uuid: str) -> HTTPValidationError | ReportStatusResponse | None:
        return _get_report_status.sync(client=self._client, report_uuid=report_uuid)

    def list_reports(self) -> list[ReportResponse] | None:
        return _list_reports.sync(client=self._client)

    def list_scheduled_reports(self, *, org_id: int | Unset | None = UNSET) -> HTTPValidationError | list[ScheduledReportResponse] | None:
        return _list_scheduled_reports.sync(client=self._client, org_id=org_id)

    def send_scheduled_report_now_endpoint(self, report_id: int) -> Any | HTTPValidationError | None:
        return _send_scheduled_report_now_endpoint.sync(client=self._client, report_id=report_id)

    def update_scheduled_report(self, report_id: int, *, body: ScheduledReportUpdate) -> HTTPValidationError | ScheduledReportResponse | None:
        return _update_scheduled_report.sync(client=self._client, report_id=report_id, body=body)


class AsyncReports:
    def __init__(self, client) -> None:
        self._client = client

    async def create_scheduled_report(self, *, body: ScheduledReportCreate) -> HTTPValidationError | ScheduledReportResponse | None:
        return await _create_scheduled_report.asyncio(client=self._client, body=body)

    async def delete_report(self, report_uuid: str) -> Any | HTTPValidationError | None:
        return await _delete_report.asyncio(client=self._client, report_uuid=report_uuid)

    async def delete_scheduled_report(self, report_id: int) -> Any | HTTPValidationError | None:
        return await _delete_scheduled_report.asyncio(client=self._client, report_id=report_id)

    async def download_report(self, report_uuid: str) -> Any | HTTPValidationError | None:
        return await _download_report.asyncio(client=self._client, report_uuid=report_uuid)

    async def generate_report(self, *, body: ReportGenerateRequest) -> Any | HTTPValidationError | None:
        return await _generate_report.asyncio(client=self._client, body=body)

    async def get_report_status(self, report_uuid: str) -> HTTPValidationError | ReportStatusResponse | None:
        return await _get_report_status.asyncio(client=self._client, report_uuid=report_uuid)

    async def list_reports(self) -> list[ReportResponse] | None:
        return await _list_reports.asyncio(client=self._client)

    async def list_scheduled_reports(self, *, org_id: int | Unset | None = UNSET) -> HTTPValidationError | list[ScheduledReportResponse] | None:
        return await _list_scheduled_reports.asyncio(client=self._client, org_id=org_id)

    async def send_scheduled_report_now_endpoint(self, report_id: int) -> Any | HTTPValidationError | None:
        return await _send_scheduled_report_now_endpoint.asyncio(client=self._client, report_id=report_id)

    async def update_scheduled_report(self, report_id: int, *, body: ScheduledReportUpdate) -> HTTPValidationError | ScheduledReportResponse | None:
        return await _update_scheduled_report.asyncio(client=self._client, report_id=report_id, body=body)
