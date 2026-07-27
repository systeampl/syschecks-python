from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.playbook_response_trigger_conditions_type_0 import (
        PlaybookResponseTriggerConditionsType0,
    )


T = TypeVar("T", bound="PlaybookResponse")


@_attrs_define
class PlaybookResponse:
    """
    Attributes:
        id (int):
        organization_id (int):
        name (str):
        description (None | str):
        is_active (bool):
        trigger_type (str):
        trigger_conditions (None | PlaybookResponseTriggerConditionsType0):
        service_id (int | None):
        suppress_default_notifications (bool):
        steps (list[Any]):
        created_by_id (int):
        created_at (str):
        updated_at (str):
    """

    id: int
    organization_id: int
    name: str
    description: None | str
    is_active: bool
    trigger_type: str
    trigger_conditions: None | PlaybookResponseTriggerConditionsType0
    service_id: int | None
    suppress_default_notifications: bool
    steps: list[Any]
    created_by_id: int
    created_at: str
    updated_at: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.playbook_response_trigger_conditions_type_0 import (
            PlaybookResponseTriggerConditionsType0,
        )

        id = self.id

        organization_id = self.organization_id

        name = self.name

        description: None | str
        description = self.description

        is_active = self.is_active

        trigger_type = self.trigger_type

        trigger_conditions: dict[str, Any] | None
        if isinstance(self.trigger_conditions, PlaybookResponseTriggerConditionsType0):
            trigger_conditions = self.trigger_conditions.to_dict()
        else:
            trigger_conditions = self.trigger_conditions

        service_id: int | None
        service_id = self.service_id

        suppress_default_notifications = self.suppress_default_notifications

        steps = self.steps

        created_by_id = self.created_by_id

        created_at = self.created_at

        updated_at = self.updated_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "organization_id": organization_id,
                "name": name,
                "description": description,
                "is_active": is_active,
                "trigger_type": trigger_type,
                "trigger_conditions": trigger_conditions,
                "service_id": service_id,
                "suppress_default_notifications": suppress_default_notifications,
                "steps": steps,
                "created_by_id": created_by_id,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.playbook_response_trigger_conditions_type_0 import (
            PlaybookResponseTriggerConditionsType0,
        )

        d = dict(src_dict)
        id = d.pop("id")

        organization_id = d.pop("organization_id")

        name = d.pop("name")

        def _parse_description(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        description = _parse_description(d.pop("description"))

        is_active = d.pop("is_active")

        trigger_type = d.pop("trigger_type")

        def _parse_trigger_conditions(
            data: object,
        ) -> None | PlaybookResponseTriggerConditionsType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                trigger_conditions_type_0 = (
                    PlaybookResponseTriggerConditionsType0.from_dict(data)
                )

                return trigger_conditions_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PlaybookResponseTriggerConditionsType0, data)

        trigger_conditions = _parse_trigger_conditions(d.pop("trigger_conditions"))

        def _parse_service_id(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        service_id = _parse_service_id(d.pop("service_id"))

        suppress_default_notifications = d.pop("suppress_default_notifications")

        steps = cast(list[Any], d.pop("steps"))

        created_by_id = d.pop("created_by_id")

        created_at = d.pop("created_at")

        updated_at = d.pop("updated_at")

        playbook_response = cls(
            id=id,
            organization_id=organization_id,
            name=name,
            description=description,
            is_active=is_active,
            trigger_type=trigger_type,
            trigger_conditions=trigger_conditions,
            service_id=service_id,
            suppress_default_notifications=suppress_default_notifications,
            steps=steps,
            created_by_id=created_by_id,
            created_at=created_at,
            updated_at=updated_at,
        )

        playbook_response.additional_properties = d
        return playbook_response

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
