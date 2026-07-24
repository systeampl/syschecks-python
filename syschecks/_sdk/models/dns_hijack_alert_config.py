from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="DnsHijackAlertConfig")


@_attrs_define
class DnsHijackAlertConfig:
    """
    Attributes:
        dns_hijack_alert_enabled (bool):
        dns_expected_ips (list[str] | None | Unset):
        dns_hijack_alert_channel_ids (None | str | Unset):
    """

    dns_hijack_alert_enabled: bool
    dns_expected_ips: list[str] | None | Unset = UNSET
    dns_hijack_alert_channel_ids: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        dns_hijack_alert_enabled = self.dns_hijack_alert_enabled

        dns_expected_ips: list[str] | None | Unset
        if isinstance(self.dns_expected_ips, Unset):
            dns_expected_ips = UNSET
        elif isinstance(self.dns_expected_ips, list):
            dns_expected_ips = self.dns_expected_ips

        else:
            dns_expected_ips = self.dns_expected_ips

        dns_hijack_alert_channel_ids: None | str | Unset
        if isinstance(self.dns_hijack_alert_channel_ids, Unset):
            dns_hijack_alert_channel_ids = UNSET
        else:
            dns_hijack_alert_channel_ids = self.dns_hijack_alert_channel_ids

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "dns_hijack_alert_enabled": dns_hijack_alert_enabled,
            }
        )
        if dns_expected_ips is not UNSET:
            field_dict["dns_expected_ips"] = dns_expected_ips
        if dns_hijack_alert_channel_ids is not UNSET:
            field_dict["dns_hijack_alert_channel_ids"] = dns_hijack_alert_channel_ids

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        dns_hijack_alert_enabled = d.pop("dns_hijack_alert_enabled")

        def _parse_dns_expected_ips(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                dns_expected_ips_type_0 = cast(list[str], data)

                return dns_expected_ips_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        dns_expected_ips = _parse_dns_expected_ips(d.pop("dns_expected_ips", UNSET))

        def _parse_dns_hijack_alert_channel_ids(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        dns_hijack_alert_channel_ids = _parse_dns_hijack_alert_channel_ids(
            d.pop("dns_hijack_alert_channel_ids", UNSET)
        )

        dns_hijack_alert_config = cls(
            dns_hijack_alert_enabled=dns_hijack_alert_enabled,
            dns_expected_ips=dns_expected_ips,
            dns_hijack_alert_channel_ids=dns_hijack_alert_channel_ids,
        )

        dns_hijack_alert_config.additional_properties = d
        return dns_hijack_alert_config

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
