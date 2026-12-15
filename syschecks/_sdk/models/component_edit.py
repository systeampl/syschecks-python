from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ComponentEdit")


@_attrs_define
class ComponentEdit:
    """
    Attributes:
        description (None | str | Unset):
        group_id (int | None | Unset):
        name (None | str | Unset):
        show_incident_history (bool | None | Unset):
        show_latency (bool | None | Unset):
        show_uptime (bool | None | Unset):
        status (None | str | Unset):
    """

    description: None | str | Unset = UNSET
    group_id: int | None | Unset = UNSET
    name: None | str | Unset = UNSET
    show_incident_history: bool | None | Unset = UNSET
    show_latency: bool | None | Unset = UNSET
    show_uptime: bool | None | Unset = UNSET
    status: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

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

        show_incident_history: bool | None | Unset
        if isinstance(self.show_incident_history, Unset):
            show_incident_history = UNSET
        else:
            show_incident_history = self.show_incident_history

        show_latency: bool | None | Unset
        if isinstance(self.show_latency, Unset):
            show_latency = UNSET
        else:
            show_latency = self.show_latency

        show_uptime: bool | None | Unset
        if isinstance(self.show_uptime, Unset):
            show_uptime = UNSET
        else:
            show_uptime = self.show_uptime

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if description is not UNSET:
            field_dict["description"] = description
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

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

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

        def _parse_show_incident_history(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        show_incident_history = _parse_show_incident_history(
            d.pop("show_incident_history", UNSET)
        )

        def _parse_show_latency(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        show_latency = _parse_show_latency(d.pop("show_latency", UNSET))

        def _parse_show_uptime(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        show_uptime = _parse_show_uptime(d.pop("show_uptime", UNSET))

        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))

        component_edit = cls(
            description=description,
            group_id=group_id,
            name=name,
            show_incident_history=show_incident_history,
            show_latency=show_latency,
            show_uptime=show_uptime,
            status=status,
        )

        component_edit.additional_properties = d
        return component_edit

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
