from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.dns_multi_record_config_records_type_0 import (
        DnsMultiRecordConfigRecordsType0,
    )


T = TypeVar("T", bound="DnsMultiRecordConfig")


@_attrs_define
class DnsMultiRecordConfig:
    """
    Attributes:
        enabled (bool):
        records (DnsMultiRecordConfigRecordsType0 | None | Unset):
        dns_servers (list[str] | None | Unset):
        compare_servers (bool | None | Unset):  Default: False.
        timeout_per_record (int | None | Unset):  Default: 5.
    """

    enabled: bool
    records: DnsMultiRecordConfigRecordsType0 | None | Unset = UNSET
    dns_servers: list[str] | None | Unset = UNSET
    compare_servers: bool | None | Unset = False
    timeout_per_record: int | None | Unset = 5
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.dns_multi_record_config_records_type_0 import (
            DnsMultiRecordConfigRecordsType0,
        )

        enabled = self.enabled

        records: dict[str, Any] | None | Unset
        if isinstance(self.records, Unset):
            records = UNSET
        elif isinstance(self.records, DnsMultiRecordConfigRecordsType0):
            records = self.records.to_dict()
        else:
            records = self.records

        dns_servers: list[str] | None | Unset
        if isinstance(self.dns_servers, Unset):
            dns_servers = UNSET
        elif isinstance(self.dns_servers, list):
            dns_servers = self.dns_servers

        else:
            dns_servers = self.dns_servers

        compare_servers: bool | None | Unset
        if isinstance(self.compare_servers, Unset):
            compare_servers = UNSET
        else:
            compare_servers = self.compare_servers

        timeout_per_record: int | None | Unset
        if isinstance(self.timeout_per_record, Unset):
            timeout_per_record = UNSET
        else:
            timeout_per_record = self.timeout_per_record

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "enabled": enabled,
            }
        )
        if records is not UNSET:
            field_dict["records"] = records
        if dns_servers is not UNSET:
            field_dict["dns_servers"] = dns_servers
        if compare_servers is not UNSET:
            field_dict["compare_servers"] = compare_servers
        if timeout_per_record is not UNSET:
            field_dict["timeout_per_record"] = timeout_per_record

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.dns_multi_record_config_records_type_0 import (
            DnsMultiRecordConfigRecordsType0,
        )

        d = dict(src_dict)
        enabled = d.pop("enabled")

        def _parse_records(
            data: object,
        ) -> DnsMultiRecordConfigRecordsType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                records_type_0 = DnsMultiRecordConfigRecordsType0.from_dict(data)

                return records_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DnsMultiRecordConfigRecordsType0 | None | Unset, data)

        records = _parse_records(d.pop("records", UNSET))

        def _parse_dns_servers(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                dns_servers_type_0 = cast(list[str], data)

                return dns_servers_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        dns_servers = _parse_dns_servers(d.pop("dns_servers", UNSET))

        def _parse_compare_servers(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        compare_servers = _parse_compare_servers(d.pop("compare_servers", UNSET))

        def _parse_timeout_per_record(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        timeout_per_record = _parse_timeout_per_record(
            d.pop("timeout_per_record", UNSET)
        )

        dns_multi_record_config = cls(
            enabled=enabled,
            records=records,
            dns_servers=dns_servers,
            compare_servers=compare_servers,
            timeout_per_record=timeout_per_record,
        )

        dns_multi_record_config.additional_properties = d
        return dns_multi_record_config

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
