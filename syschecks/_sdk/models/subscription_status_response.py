from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

T = TypeVar("T", bound="SubscriptionStatusResponse")


@_attrs_define
class SubscriptionStatusResponse:
    """
    Attributes:
        plan_name (str):
        plan_type (str):
        stripe_subscription_id (None | str):
        status (None | str):
        current_period_end (None | str):
    """

    plan_name: str
    plan_type: str
    stripe_subscription_id: None | str
    status: None | str
    current_period_end: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        plan_name = self.plan_name

        plan_type = self.plan_type

        stripe_subscription_id: None | str
        stripe_subscription_id = self.stripe_subscription_id

        status: None | str
        status = self.status

        current_period_end: None | str
        current_period_end = self.current_period_end

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "plan_name": plan_name,
                "plan_type": plan_type,
                "stripe_subscription_id": stripe_subscription_id,
                "status": status,
                "current_period_end": current_period_end,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        plan_name = d.pop("plan_name")

        plan_type = d.pop("plan_type")

        def _parse_stripe_subscription_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        stripe_subscription_id = _parse_stripe_subscription_id(
            d.pop("stripe_subscription_id")
        )

        def _parse_status(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        status = _parse_status(d.pop("status"))

        def _parse_current_period_end(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        current_period_end = _parse_current_period_end(d.pop("current_period_end"))

        subscription_status_response = cls(
            plan_name=plan_name,
            plan_type=plan_type,
            stripe_subscription_id=stripe_subscription_id,
            status=status,
            current_period_end=current_period_end,
        )

        subscription_status_response.additional_properties = d
        return subscription_status_response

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
