from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="AgentHeartbeatRequest")


@_attrs_define
class AgentHeartbeatRequest:
    """
    Attributes:
        version (None | str | Unset):
        hostname (None | str | Unset):
        os_info (None | str | Unset):
        public_ip (None | str | Unset):
        checks_executed (int | None | Unset):  Default: 0.
        checks_failed (int | None | Unset):  Default: 0.
    """

    version: None | str | Unset = UNSET
    hostname: None | str | Unset = UNSET
    os_info: None | str | Unset = UNSET
    public_ip: None | str | Unset = UNSET
    checks_executed: int | None | Unset = 0
    checks_failed: int | None | Unset = 0
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        version: None | str | Unset
        if isinstance(self.version, Unset):
            version = UNSET
        else:
            version = self.version

        hostname: None | str | Unset
        if isinstance(self.hostname, Unset):
            hostname = UNSET
        else:
            hostname = self.hostname

        os_info: None | str | Unset
        if isinstance(self.os_info, Unset):
            os_info = UNSET
        else:
            os_info = self.os_info

        public_ip: None | str | Unset
        if isinstance(self.public_ip, Unset):
            public_ip = UNSET
        else:
            public_ip = self.public_ip

        checks_executed: int | None | Unset
        if isinstance(self.checks_executed, Unset):
            checks_executed = UNSET
        else:
            checks_executed = self.checks_executed

        checks_failed: int | None | Unset
        if isinstance(self.checks_failed, Unset):
            checks_failed = UNSET
        else:
            checks_failed = self.checks_failed

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if version is not UNSET:
            field_dict["version"] = version
        if hostname is not UNSET:
            field_dict["hostname"] = hostname
        if os_info is not UNSET:
            field_dict["os_info"] = os_info
        if public_ip is not UNSET:
            field_dict["public_ip"] = public_ip
        if checks_executed is not UNSET:
            field_dict["checks_executed"] = checks_executed
        if checks_failed is not UNSET:
            field_dict["checks_failed"] = checks_failed

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_version(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        version = _parse_version(d.pop("version", UNSET))

        def _parse_hostname(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        hostname = _parse_hostname(d.pop("hostname", UNSET))

        def _parse_os_info(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        os_info = _parse_os_info(d.pop("os_info", UNSET))

        def _parse_public_ip(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        public_ip = _parse_public_ip(d.pop("public_ip", UNSET))

        def _parse_checks_executed(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        checks_executed = _parse_checks_executed(d.pop("checks_executed", UNSET))

        def _parse_checks_failed(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        checks_failed = _parse_checks_failed(d.pop("checks_failed", UNSET))

        agent_heartbeat_request = cls(
            version=version,
            hostname=hostname,
            os_info=os_info,
            public_ip=public_ip,
            checks_executed=checks_executed,
            checks_failed=checks_failed,
        )

        agent_heartbeat_request.additional_properties = d
        return agent_heartbeat_request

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
