from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.escalation_step_schema_webhook_headers_type_0 import (
        EscalationStepSchemaWebhookHeadersType0,
    )


T = TypeVar("T", bound="EscalationStepSchema")


@_attrs_define
class EscalationStepSchema:
    """
    Attributes:
        target_type (str):
        delay_minutes (int | Unset):  Default: 0.
        id (int | None | Unset):
        step_order (int | Unset):  Default: 0.
        target_channel_id (int | None | Unset):
        target_schedule_id (int | None | Unset):
        target_user_id (int | None | Unset):
        webhook_body_template (None | str | Unset):
        webhook_headers (EscalationStepSchemaWebhookHeadersType0 | None | Unset):
        webhook_method (None | str | Unset):  Default: 'POST'.
        webhook_timeout_seconds (int | None | Unset):  Default: 30.
        webhook_url (None | str | Unset):
    """

    target_type: str
    delay_minutes: int | Unset = 0
    id: int | None | Unset = UNSET
    step_order: int | Unset = 0
    target_channel_id: int | None | Unset = UNSET
    target_schedule_id: int | None | Unset = UNSET
    target_user_id: int | None | Unset = UNSET
    webhook_body_template: None | str | Unset = UNSET
    webhook_headers: EscalationStepSchemaWebhookHeadersType0 | None | Unset = UNSET
    webhook_method: None | str | Unset = "POST"
    webhook_timeout_seconds: int | None | Unset = 30
    webhook_url: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.escalation_step_schema_webhook_headers_type_0 import (
            EscalationStepSchemaWebhookHeadersType0,
        )

        target_type = self.target_type

        delay_minutes = self.delay_minutes

        id: int | None | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        step_order = self.step_order

        target_channel_id: int | None | Unset
        if isinstance(self.target_channel_id, Unset):
            target_channel_id = UNSET
        else:
            target_channel_id = self.target_channel_id

        target_schedule_id: int | None | Unset
        if isinstance(self.target_schedule_id, Unset):
            target_schedule_id = UNSET
        else:
            target_schedule_id = self.target_schedule_id

        target_user_id: int | None | Unset
        if isinstance(self.target_user_id, Unset):
            target_user_id = UNSET
        else:
            target_user_id = self.target_user_id

        webhook_body_template: None | str | Unset
        if isinstance(self.webhook_body_template, Unset):
            webhook_body_template = UNSET
        else:
            webhook_body_template = self.webhook_body_template

        webhook_headers: dict[str, Any] | None | Unset
        if isinstance(self.webhook_headers, Unset):
            webhook_headers = UNSET
        elif isinstance(self.webhook_headers, EscalationStepSchemaWebhookHeadersType0):
            webhook_headers = self.webhook_headers.to_dict()
        else:
            webhook_headers = self.webhook_headers

        webhook_method: None | str | Unset
        if isinstance(self.webhook_method, Unset):
            webhook_method = UNSET
        else:
            webhook_method = self.webhook_method

        webhook_timeout_seconds: int | None | Unset
        if isinstance(self.webhook_timeout_seconds, Unset):
            webhook_timeout_seconds = UNSET
        else:
            webhook_timeout_seconds = self.webhook_timeout_seconds

        webhook_url: None | str | Unset
        if isinstance(self.webhook_url, Unset):
            webhook_url = UNSET
        else:
            webhook_url = self.webhook_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "target_type": target_type,
            }
        )
        if delay_minutes is not UNSET:
            field_dict["delay_minutes"] = delay_minutes
        if id is not UNSET:
            field_dict["id"] = id
        if step_order is not UNSET:
            field_dict["step_order"] = step_order
        if target_channel_id is not UNSET:
            field_dict["target_channel_id"] = target_channel_id
        if target_schedule_id is not UNSET:
            field_dict["target_schedule_id"] = target_schedule_id
        if target_user_id is not UNSET:
            field_dict["target_user_id"] = target_user_id
        if webhook_body_template is not UNSET:
            field_dict["webhook_body_template"] = webhook_body_template
        if webhook_headers is not UNSET:
            field_dict["webhook_headers"] = webhook_headers
        if webhook_method is not UNSET:
            field_dict["webhook_method"] = webhook_method
        if webhook_timeout_seconds is not UNSET:
            field_dict["webhook_timeout_seconds"] = webhook_timeout_seconds
        if webhook_url is not UNSET:
            field_dict["webhook_url"] = webhook_url

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.escalation_step_schema_webhook_headers_type_0 import (
            EscalationStepSchemaWebhookHeadersType0,
        )

        d = dict(src_dict)
        target_type = d.pop("target_type")

        delay_minutes = d.pop("delay_minutes", UNSET)

        def _parse_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        id = _parse_id(d.pop("id", UNSET))

        step_order = d.pop("step_order", UNSET)

        def _parse_target_channel_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        target_channel_id = _parse_target_channel_id(d.pop("target_channel_id", UNSET))

        def _parse_target_schedule_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        target_schedule_id = _parse_target_schedule_id(
            d.pop("target_schedule_id", UNSET)
        )

        def _parse_target_user_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        target_user_id = _parse_target_user_id(d.pop("target_user_id", UNSET))

        def _parse_webhook_body_template(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        webhook_body_template = _parse_webhook_body_template(
            d.pop("webhook_body_template", UNSET)
        )

        def _parse_webhook_headers(
            data: object,
        ) -> EscalationStepSchemaWebhookHeadersType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                webhook_headers_type_0 = (
                    EscalationStepSchemaWebhookHeadersType0.from_dict(data)
                )

                return webhook_headers_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EscalationStepSchemaWebhookHeadersType0 | None | Unset, data)

        webhook_headers = _parse_webhook_headers(d.pop("webhook_headers", UNSET))

        def _parse_webhook_method(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        webhook_method = _parse_webhook_method(d.pop("webhook_method", UNSET))

        def _parse_webhook_timeout_seconds(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        webhook_timeout_seconds = _parse_webhook_timeout_seconds(
            d.pop("webhook_timeout_seconds", UNSET)
        )

        def _parse_webhook_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        webhook_url = _parse_webhook_url(d.pop("webhook_url", UNSET))

        escalation_step_schema = cls(
            target_type=target_type,
            delay_minutes=delay_minutes,
            id=id,
            step_order=step_order,
            target_channel_id=target_channel_id,
            target_schedule_id=target_schedule_id,
            target_user_id=target_user_id,
            webhook_body_template=webhook_body_template,
            webhook_headers=webhook_headers,
            webhook_method=webhook_method,
            webhook_timeout_seconds=webhook_timeout_seconds,
            webhook_url=webhook_url,
        )

        escalation_step_schema.additional_properties = d
        return escalation_step_schema

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
