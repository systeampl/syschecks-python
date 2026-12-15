from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ComponentCreate")


@_attrs_define
class ComponentCreate:
    """
    Attributes:
        agent_id (int | None | Unset):
        check_id (int | None | Unset):
        description (None | str | Unset):
        geo_location_id (int | None | Unset):
        group_id (int | None | Unset):
        name (None | str | Unset):
        show_incident_history (bool | Unset):  Default: True.
        show_latency (bool | Unset):  Default: True.
        show_uptime (bool | Unset):  Default: True.
        status (None | str | Unset):
    """

    agent_id: int | None | Unset = UNSET
    check_id: int | None | Unset = UNSET
    description: None | str | Unset = UNSET
    geo_location_id: int | None | Unset = UNSET
    group_id: int | None | Unset = UNSET
    name: None | str | Unset = UNSET
    show_incident_history: bool | Unset = True
    show_latency: bool | Unset = True
    show_uptime: bool | Unset = True
    status: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        agent_id: int | None | Unset
        if isinstance(self.agent_id, Unset):
            agent_id = UNSET
        else:
            agent_id = self.agent_id

        check_id: int | None | Unset
        if isinstance(self.check_id, Unset):
            check_id = UNSET
        else:
            check_id = self.check_id

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        geo_location_id: int | None | Unset
        if isinstance(self.geo_location_id, Unset):
            geo_location_id = UNSET
        else:
            geo_location_id = self.geo_location_id

        group_id: int | None | Unset
        if isinstance(self.group_id, Unset):
            group_id = UNSET
        else:
            group_id = self.group_id

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        show_incident_history = self.show_incident_history

        show_latency = self.show_latency

        show_uptime = self.show_uptime

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if agent_id is not UNSET:
            field_dict["agent_id"] = agent_id
        if check_id is not UNSET:
            field_dict["check_id"] = check_id
        if description is not UNSET:
            field_dict["description"] = description
        if geo_location_id is not UNSET:
            field_dict["geo_location_id"] = geo_location_id
        if group_id is not UNSET:
            field_dict["group_id"] = group_id
        if name is not UNSET:
            field_dict["name"] = name
        if show_incident_history is not UNSET:
            field_dict["show_incident_history"] = show_incident_history
        if show_latency is not UNSET:
            field_dict["show_latency"] = show_latency
        if show_uptime is not UNSET:
            field_dict["show_uptime"] = show_uptime
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_agent_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        agent_id = _parse_agent_id(d.pop("agent_id", UNSET))

        def _parse_check_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        check_id = _parse_check_id(d.pop("check_id", UNSET))

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_geo_location_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        geo_location_id = _parse_geo_location_id(d.pop("geo_location_id", UNSET))

        def _parse_group_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        group_id = _parse_group_id(d.pop("group_id", UNSET))

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        show_incident_history = d.pop("show_incident_history", UNSET)

        show_latency = d.pop("show_latency", UNSET)

        show_uptime = d.pop("show_uptime", UNSET)

        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))

        component_create = cls(
            agent_id=agent_id,
            check_id=check_id,
            description=description,
            geo_location_id=geo_location_id,
            group_id=group_id,
            name=name,
            show_incident_history=show_incident_history,
            show_latency=show_latency,
            show_uptime=show_uptime,
            status=status,
        )

        component_create.additional_properties = d
        return component_create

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
