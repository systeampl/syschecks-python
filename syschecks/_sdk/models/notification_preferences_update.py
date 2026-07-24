from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="NotificationPreferencesUpdate")


@_attrs_define
class NotificationPreferencesUpdate:
    """Update notification preferences.

    Attributes:
        email_digest (None | str | Unset):
        marketing (bool | None | Unset):
        product_updates (bool | None | Unset):
        security_alerts (bool | None | Unset):
        check_notifications (bool | None | Unset):
    """

    email_digest: None | str | Unset = UNSET
    marketing: bool | None | Unset = UNSET
    product_updates: bool | None | Unset = UNSET
    security_alerts: bool | None | Unset = UNSET
    check_notifications: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        email_digest: None | str | Unset
        if isinstance(self.email_digest, Unset):
            email_digest = UNSET
        else:
            email_digest = self.email_digest

        marketing: bool | None | Unset
        if isinstance(self.marketing, Unset):
            marketing = UNSET
        else:
            marketing = self.marketing

        product_updates: bool | None | Unset
        if isinstance(self.product_updates, Unset):
            product_updates = UNSET
        else:
            product_updates = self.product_updates

        security_alerts: bool | None | Unset
        if isinstance(self.security_alerts, Unset):
            security_alerts = UNSET
        else:
            security_alerts = self.security_alerts

        check_notifications: bool | None | Unset
        if isinstance(self.check_notifications, Unset):
            check_notifications = UNSET
        else:
            check_notifications = self.check_notifications

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if email_digest is not UNSET:
            field_dict["email_digest"] = email_digest
        if marketing is not UNSET:
            field_dict["marketing"] = marketing
        if product_updates is not UNSET:
            field_dict["product_updates"] = product_updates
        if security_alerts is not UNSET:
            field_dict["security_alerts"] = security_alerts
        if check_notifications is not UNSET:
            field_dict["check_notifications"] = check_notifications

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_email_digest(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        email_digest = _parse_email_digest(d.pop("email_digest", UNSET))

        def _parse_marketing(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        marketing = _parse_marketing(d.pop("marketing", UNSET))

        def _parse_product_updates(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        product_updates = _parse_product_updates(d.pop("product_updates", UNSET))

        def _parse_security_alerts(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        security_alerts = _parse_security_alerts(d.pop("security_alerts", UNSET))

        def _parse_check_notifications(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        check_notifications = _parse_check_notifications(
            d.pop("check_notifications", UNSET)
        )

        notification_preferences_update = cls(
            email_digest=email_digest,
            marketing=marketing,
            product_updates=product_updates,
            security_alerts=security_alerts,
            check_notifications=check_notifications,
        )

        notification_preferences_update.additional_properties = d
        return notification_preferences_update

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
