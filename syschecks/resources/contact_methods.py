"""Auto-generated resource facade. Do not edit by hand."""
from __future__ import annotations

from syschecks._sdk.models.contact_method_create import ContactMethodCreate
from syschecks._sdk.models.contact_method_created_response import ContactMethodCreatedResponse
from syschecks._sdk.models.contact_method_response import ContactMethodResponse
from syschecks._sdk.models.contact_method_update import ContactMethodUpdate
from syschecks._sdk.models.contact_method_verify_response import ContactMethodVerifyResponse
from syschecks._sdk.models.http_validation_error import HTTPValidationError
from syschecks._sdk.models.notification_rule_item import NotificationRuleItem
from syschecks._sdk.models.notification_rules_update import NotificationRulesUpdate
from syschecks._sdk.models.verify_request import VerifyRequest
from typing import Any
from .._sdk.api.contact_methods import create_contact_method as _create_contact_method
from .._sdk.api.contact_methods import delete_contact_method as _delete_contact_method
from .._sdk.api.contact_methods import list_contact_methods as _list_contact_methods
from .._sdk.api.contact_methods import list_notification_rules as _list_notification_rules
from .._sdk.api.contact_methods import replace_notification_rules as _replace_notification_rules
from .._sdk.api.contact_methods import resend_verification as _resend_verification
from .._sdk.api.contact_methods import test_contact_method as _test_contact_method
from .._sdk.api.contact_methods import update_contact_method as _update_contact_method
from .._sdk.api.contact_methods import verify_contact_method as _verify_contact_method


class ContactMethods:
    def __init__(self, client) -> None:
        self._client = client

    def create_contact_method(self, *, body: ContactMethodCreate) -> ContactMethodCreatedResponse | HTTPValidationError | None:
        return _create_contact_method.sync(client=self._client, body=body)

    def delete_contact_method(self, method_id: int) -> Any | HTTPValidationError | None:
        return _delete_contact_method.sync(client=self._client, method_id=method_id)

    def list_contact_methods(self) -> list[ContactMethodResponse] | None:
        return _list_contact_methods.sync(client=self._client)

    def list_notification_rules(self) -> list[NotificationRuleItem] | None:
        return _list_notification_rules.sync(client=self._client)

    def replace_notification_rules(self, *, body: NotificationRulesUpdate) -> HTTPValidationError | list[NotificationRuleItem] | None:
        return _replace_notification_rules.sync(client=self._client, body=body)

    def resend_verification(self, method_id: int) -> ContactMethodVerifyResponse | HTTPValidationError | None:
        return _resend_verification.sync(client=self._client, method_id=method_id)

    def test_contact_method(self, method_id: int) -> ContactMethodVerifyResponse | HTTPValidationError | None:
        return _test_contact_method.sync(client=self._client, method_id=method_id)

    def update_contact_method(self, method_id: int, *, body: ContactMethodUpdate) -> ContactMethodResponse | HTTPValidationError | None:
        return _update_contact_method.sync(client=self._client, method_id=method_id, body=body)

    def verify_contact_method(self, method_id: int, *, body: VerifyRequest) -> ContactMethodVerifyResponse | HTTPValidationError | None:
        return _verify_contact_method.sync(client=self._client, method_id=method_id, body=body)


class AsyncContactMethods:
    def __init__(self, client) -> None:
        self._client = client

    async def create_contact_method(self, *, body: ContactMethodCreate) -> ContactMethodCreatedResponse | HTTPValidationError | None:
        return await _create_contact_method.asyncio(client=self._client, body=body)

    async def delete_contact_method(self, method_id: int) -> Any | HTTPValidationError | None:
        return await _delete_contact_method.asyncio(client=self._client, method_id=method_id)

    async def list_contact_methods(self) -> list[ContactMethodResponse] | None:
        return await _list_contact_methods.asyncio(client=self._client)

    async def list_notification_rules(self) -> list[NotificationRuleItem] | None:
        return await _list_notification_rules.asyncio(client=self._client)

    async def replace_notification_rules(self, *, body: NotificationRulesUpdate) -> HTTPValidationError | list[NotificationRuleItem] | None:
        return await _replace_notification_rules.asyncio(client=self._client, body=body)

    async def resend_verification(self, method_id: int) -> ContactMethodVerifyResponse | HTTPValidationError | None:
        return await _resend_verification.asyncio(client=self._client, method_id=method_id)

    async def test_contact_method(self, method_id: int) -> ContactMethodVerifyResponse | HTTPValidationError | None:
        return await _test_contact_method.asyncio(client=self._client, method_id=method_id)

    async def update_contact_method(self, method_id: int, *, body: ContactMethodUpdate) -> ContactMethodResponse | HTTPValidationError | None:
        return await _update_contact_method.asyncio(client=self._client, method_id=method_id, body=body)

    async def verify_contact_method(self, method_id: int, *, body: VerifyRequest) -> ContactMethodVerifyResponse | HTTPValidationError | None:
        return await _verify_contact_method.asyncio(client=self._client, method_id=method_id, body=body)
