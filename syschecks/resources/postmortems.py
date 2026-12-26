"""Auto-generated resource facade. Do not edit by hand."""
from __future__ import annotations

from syschecks._sdk.models.approval_in import ApprovalIn
from syschecks._sdk.models.comment_in import CommentIn
from syschecks._sdk.models.export_postmortem_audience import ExportPostmortemAudience
from syschecks._sdk.models.http_validation_error import HTTPValidationError
from syschecks._sdk.models.postmortem_create import PostmortemCreate
from syschecks._sdk.models.postmortem_update import PostmortemUpdate
from syschecks._sdk.models.publish_request import PublishRequest
from syschecks._sdk.models.review_request import ReviewRequest
from syschecks._sdk.types import UNSET
from syschecks._sdk.types import Unset
from typing import Any
from .._sdk.api.postmortems import add_comment as _add_comment
from .._sdk.api.postmortems import create_postmortem as _create_postmortem
from .._sdk.api.postmortems import customer_preview as _customer_preview
from .._sdk.api.postmortems import delete_comment as _delete_comment
from .._sdk.api.postmortems import delete_postmortem as _delete_postmortem
from .._sdk.api.postmortems import export_postmortem as _export_postmortem
from .._sdk.api.postmortems import get_postmortem as _get_postmortem
from .._sdk.api.postmortems import get_review as _get_review
from .._sdk.api.postmortems import list_postmortems as _list_postmortems
from .._sdk.api.postmortems import list_publications as _list_publications
from .._sdk.api.postmortems import publish_on_status_page as _publish_on_status_page
from .._sdk.api.postmortems import remove_from_status_page as _remove_from_status_page
from .._sdk.api.postmortems import remove_reviewer as _remove_reviewer
from .._sdk.api.postmortems import request_review as _request_review
from .._sdk.api.postmortems import set_approval as _set_approval
from .._sdk.api.postmortems import update_postmortem as _update_postmortem


class Postmortems:
    def __init__(self, client) -> None:
        self._client = client

    def add_comment(self, org_id: int, pm_id: int, *, body: CommentIn) -> Any | HTTPValidationError | None:
        return _add_comment.sync(client=self._client, org_id=org_id, pm_id=pm_id, body=body)

    def create_postmortem(self, org_id: int, *, body: PostmortemCreate) -> Any | HTTPValidationError | None:
        return _create_postmortem.sync(client=self._client, org_id=org_id, body=body)

    def customer_preview(self, org_id: int, pm_id: int) -> Any | HTTPValidationError | None:
        return _customer_preview.sync(client=self._client, org_id=org_id, pm_id=pm_id)

    def delete_comment(self, org_id: int, pm_id: int, comment_id: int) -> Any | HTTPValidationError | None:
        return _delete_comment.sync(client=self._client, org_id=org_id, pm_id=pm_id, comment_id=comment_id)

    def delete_postmortem(self, org_id: int, pm_id: int) -> Any | HTTPValidationError | None:
        return _delete_postmortem.sync(client=self._client, org_id=org_id, pm_id=pm_id)

    def export_postmortem(self, org_id: int, pm_id: int, *, format_: str, audience: ExportPostmortemAudience | Unset = ExportPostmortemAudience.INTERNAL) -> Any | HTTPValidationError | None:
        return _export_postmortem.sync(client=self._client, org_id=org_id, pm_id=pm_id, format_=format_, audience=audience)

    def get_postmortem(self, org_id: int, pm_id: int) -> Any | HTTPValidationError | None:
        return _get_postmortem.sync(client=self._client, org_id=org_id, pm_id=pm_id)

    def get_review(self, org_id: int, pm_id: int) -> Any | HTTPValidationError | None:
        return _get_review.sync(client=self._client, org_id=org_id, pm_id=pm_id)

    def list_postmortems(self, org_id: int, *, status: str | Unset | None = UNSET, limit: int | Unset = 50, offset: int | Unset = 0) -> Any | HTTPValidationError | None:
        return _list_postmortems.sync(client=self._client, org_id=org_id, status=status, limit=limit, offset=offset)

    def list_publications(self, org_id: int, pm_id: int) -> Any | HTTPValidationError | None:
        return _list_publications.sync(client=self._client, org_id=org_id, pm_id=pm_id)

    def publish_on_status_page(self, org_id: int, pm_id: int, page_id: int, *, body: PublishRequest | Unset = UNSET) -> Any | HTTPValidationError | None:
        return _publish_on_status_page.sync(client=self._client, org_id=org_id, pm_id=pm_id, page_id=page_id, body=body)

    def remove_from_status_page(self, org_id: int, pm_id: int, page_id: int) -> Any | HTTPValidationError | None:
        return _remove_from_status_page.sync(client=self._client, org_id=org_id, pm_id=pm_id, page_id=page_id)

    def remove_reviewer(self, org_id: int, pm_id: int, user_id: int) -> Any | HTTPValidationError | None:
        return _remove_reviewer.sync(client=self._client, org_id=org_id, pm_id=pm_id, user_id=user_id)

    def request_review(self, org_id: int, pm_id: int, *, body: ReviewRequest) -> Any | HTTPValidationError | None:
        return _request_review.sync(client=self._client, org_id=org_id, pm_id=pm_id, body=body)

    def set_approval(self, org_id: int, pm_id: int, *, body: ApprovalIn) -> Any | HTTPValidationError | None:
        return _set_approval.sync(client=self._client, org_id=org_id, pm_id=pm_id, body=body)

    def update_postmortem(self, org_id: int, pm_id: int, *, body: PostmortemUpdate) -> Any | HTTPValidationError | None:
        return _update_postmortem.sync(client=self._client, org_id=org_id, pm_id=pm_id, body=body)


class AsyncPostmortems:
    def __init__(self, client) -> None:
        self._client = client

    async def add_comment(self, org_id: int, pm_id: int, *, body: CommentIn) -> Any | HTTPValidationError | None:
        return await _add_comment.asyncio(client=self._client, org_id=org_id, pm_id=pm_id, body=body)

    async def create_postmortem(self, org_id: int, *, body: PostmortemCreate) -> Any | HTTPValidationError | None:
        return await _create_postmortem.asyncio(client=self._client, org_id=org_id, body=body)

    async def customer_preview(self, org_id: int, pm_id: int) -> Any | HTTPValidationError | None:
        return await _customer_preview.asyncio(client=self._client, org_id=org_id, pm_id=pm_id)

    async def delete_comment(self, org_id: int, pm_id: int, comment_id: int) -> Any | HTTPValidationError | None:
        return await _delete_comment.asyncio(client=self._client, org_id=org_id, pm_id=pm_id, comment_id=comment_id)

    async def delete_postmortem(self, org_id: int, pm_id: int) -> Any | HTTPValidationError | None:
        return await _delete_postmortem.asyncio(client=self._client, org_id=org_id, pm_id=pm_id)

    async def export_postmortem(self, org_id: int, pm_id: int, *, format_: str, audience: ExportPostmortemAudience | Unset = ExportPostmortemAudience.INTERNAL) -> Any | HTTPValidationError | None:
        return await _export_postmortem.asyncio(client=self._client, org_id=org_id, pm_id=pm_id, format_=format_, audience=audience)

    async def get_postmortem(self, org_id: int, pm_id: int) -> Any | HTTPValidationError | None:
        return await _get_postmortem.asyncio(client=self._client, org_id=org_id, pm_id=pm_id)

    async def get_review(self, org_id: int, pm_id: int) -> Any | HTTPValidationError | None:
        return await _get_review.asyncio(client=self._client, org_id=org_id, pm_id=pm_id)

    async def list_postmortems(self, org_id: int, *, status: str | Unset | None = UNSET, limit: int | Unset = 50, offset: int | Unset = 0) -> Any | HTTPValidationError | None:
        return await _list_postmortems.asyncio(client=self._client, org_id=org_id, status=status, limit=limit, offset=offset)

    async def list_publications(self, org_id: int, pm_id: int) -> Any | HTTPValidationError | None:
        return await _list_publications.asyncio(client=self._client, org_id=org_id, pm_id=pm_id)

    async def publish_on_status_page(self, org_id: int, pm_id: int, page_id: int, *, body: PublishRequest | Unset = UNSET) -> Any | HTTPValidationError | None:
        return await _publish_on_status_page.asyncio(client=self._client, org_id=org_id, pm_id=pm_id, page_id=page_id, body=body)

    async def remove_from_status_page(self, org_id: int, pm_id: int, page_id: int) -> Any | HTTPValidationError | None:
        return await _remove_from_status_page.asyncio(client=self._client, org_id=org_id, pm_id=pm_id, page_id=page_id)

    async def remove_reviewer(self, org_id: int, pm_id: int, user_id: int) -> Any | HTTPValidationError | None:
        return await _remove_reviewer.asyncio(client=self._client, org_id=org_id, pm_id=pm_id, user_id=user_id)

    async def request_review(self, org_id: int, pm_id: int, *, body: ReviewRequest) -> Any | HTTPValidationError | None:
        return await _request_review.asyncio(client=self._client, org_id=org_id, pm_id=pm_id, body=body)

    async def set_approval(self, org_id: int, pm_id: int, *, body: ApprovalIn) -> Any | HTTPValidationError | None:
        return await _set_approval.asyncio(client=self._client, org_id=org_id, pm_id=pm_id, body=body)

    async def update_postmortem(self, org_id: int, pm_id: int, *, body: PostmortemUpdate) -> Any | HTTPValidationError | None:
        return await _update_postmortem.asyncio(client=self._client, org_id=org_id, pm_id=pm_id, body=body)
