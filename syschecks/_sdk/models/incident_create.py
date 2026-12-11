from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.affected_component_in import AffectedComponentIn


T = TypeVar("T", bound="IncidentCreate")


@_attrs_define
class IncidentCreate:
    """
    Attributes:
        message (str):
        title (str):
        affected_components (list[AffectedComponentIn] | None | Unset):
        impact (str | Unset):  Default: 'minor'.
        notify (bool | Unset):  Default: True.
        source_inbound_incident_id (int | None | Unset):
        status (str | Unset):  Default: 'investigating'.
    """

    message: str
    title: str
    affected_components: list[AffectedComponentIn] | None | Unset = UNSET
    impact: str | Unset = "minor"
    notify: bool | Unset = True
    source_inbound_incident_id: int | None | Unset = UNSET
    status: str | Unset = "investigating"
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        message = self.message

        title = self.title

        affected_components: list[dict[str, Any]] | None | Unset
        if isinstance(self.affected_components, Unset):
            affected_components = UNSET
        elif isinstance(self.affected_components, list):
            affected_components = []
            for affected_components_type_0_item_data in self.affected_components:
                affected_components_type_0_item = (
                    affected_components_type_0_item_data.to_dict()
                )
                affected_components.append(affected_components_type_0_item)

        else:
            affected_components = self.affected_components

        impact = self.impact

        notify = self.notify

        source_inbound_incident_id: int | None | Unset
        if isinstance(self.source_inbound_incident_id, Unset):
            source_inbound_incident_id = UNSET
        else:
            source_inbound_incident_id = self.source_inbound_incident_id

        status = self.status

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "message": message,
                "title": title,
            }
        )
        if affected_components is not UNSET:
            field_dict["affected_components"] = affected_components
        if impact is not UNSET:
            field_dict["impact"] = impact
        if notify is not UNSET:
            field_dict["notify"] = notify
        if source_inbound_incident_id is not UNSET:
            field_dict["source_inbound_incident_id"] = source_inbound_incident_id
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.affected_component_in import AffectedComponentIn

        d = dict(src_dict)
        message = d.pop("message")

        title = d.pop("title")

        def _parse_affected_components(
            data: object,
        ) -> list[AffectedComponentIn] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                affected_components_type_0 = []
                _affected_components_type_0 = data
                for affected_components_type_0_item_data in _affected_components_type_0:
                    affected_components_type_0_item = AffectedComponentIn.from_dict(
                        affected_components_type_0_item_data
                    )

                    affected_components_type_0.append(affected_components_type_0_item)

                return affected_components_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[AffectedComponentIn] | None | Unset, data)

        affected_components = _parse_affected_components(
            d.pop("affected_components", UNSET)
        )

        impact = d.pop("impact", UNSET)

        notify = d.pop("notify", UNSET)

        def _parse_source_inbound_incident_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        source_inbound_incident_id = _parse_source_inbound_incident_id(
            d.pop("source_inbound_incident_id", UNSET)
        )

        status = d.pop("status", UNSET)

        incident_create = cls(
            message=message,
            title=title,
            affected_components=affected_components,
            impact=impact,
            notify=notify,
            source_inbound_incident_id=source_inbound_incident_id,
            status=status,
        )

        incident_create.additional_properties = d
        return incident_create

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
