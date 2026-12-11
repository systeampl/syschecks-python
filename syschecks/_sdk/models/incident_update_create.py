from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.affected_component_in import AffectedComponentIn


T = TypeVar("T", bound="IncidentUpdateCreate")


@_attrs_define
class IncidentUpdateCreate:
    """
    Attributes:
        message (str):
        status (str):
        affected_components (list[AffectedComponentIn] | None | Unset):
        notify (bool | None | Unset):
    """

    message: str
    status: str
    affected_components: list[AffectedComponentIn] | None | Unset = UNSET
    notify: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        message = self.message

        status = self.status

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

        notify: bool | None | Unset
        if isinstance(self.notify, Unset):
            notify = UNSET
        else:
            notify = self.notify

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "message": message,
                "status": status,
            }
        )
        if affected_components is not UNSET:
            field_dict["affected_components"] = affected_components
        if notify is not UNSET:
            field_dict["notify"] = notify

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.affected_component_in import AffectedComponentIn

        d = dict(src_dict)
        message = d.pop("message")

        status = d.pop("status")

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

        def _parse_notify(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        notify = _parse_notify(d.pop("notify", UNSET))

        incident_update_create = cls(
            message=message,
            status=status,
            affected_components=affected_components,
            notify=notify,
        )

        incident_update_create.additional_properties = d
        return incident_update_create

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
