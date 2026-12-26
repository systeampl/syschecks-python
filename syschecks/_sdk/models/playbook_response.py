from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.playbook_response_trigger_conditions_type_0 import (
        PlaybookResponseTriggerConditionsType0,
    )


T = TypeVar("T", bound="PlaybookResponse")


@_attrs_define
class PlaybookResponse:
    """
    Attributes:
        created_at (str):
        description (None | str):
        id (int):
        is_active (bool):
        name (str):
        organization_id (int):
        service_id (int | None):
        steps (list[Any]):
        suppress_default_notifications (bool):
        trigger_conditions (None | PlaybookResponseTriggerConditionsType0):
        trigger_type (str):
        updated_at (str):
        created_by_id (int | None | Unset):
        war_rooms_turned_on (bool | Unset):  Default: False.
    """

    created_at: str
    description: None | str
    id: int
    is_active: bool
    name: str
    organization_id: int
    service_id: int | None
    steps: list[Any]
    suppress_default_notifications: bool
    trigger_conditions: None | PlaybookResponseTriggerConditionsType0
    trigger_type: str
    updated_at: str
    created_by_id: int | None | Unset = UNSET
    war_rooms_turned_on: bool | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.playbook_response_trigger_conditions_type_0 import (
            PlaybookResponseTriggerConditionsType0,
        )

        created_at = self.created_at

        description: None | str
        description = self.description

        id = self.id

        is_active = self.is_active

        name = self.name

        organization_id = self.organization_id

        service_id: int | None
        service_id = self.service_id

        steps = self.steps

        suppress_default_notifications = self.suppress_default_notifications

        trigger_conditions: dict[str, Any] | None
        if isinstance(self.trigger_conditions, PlaybookResponseTriggerConditionsType0):
            trigger_conditions = self.trigger_conditions.to_dict()
        else:
            trigger_conditions = self.trigger_conditions

        trigger_type = self.trigger_type

        updated_at = self.updated_at

        created_by_id: int | None | Unset
        if isinstance(self.created_by_id, Unset):
            created_by_id = UNSET
        else:
            created_by_id = self.created_by_id

        war_rooms_turned_on = self.war_rooms_turned_on

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "created_at": created_at,
                "description": description,
                "id": id,
                "is_active": is_active,
                "name": name,
                "organization_id": organization_id,
                "service_id": service_id,
                "steps": steps,
                "suppress_default_notifications": suppress_default_notifications,
                "trigger_conditions": trigger_conditions,
                "trigger_type": trigger_type,
                "updated_at": updated_at,
            }
        )
        if created_by_id is not UNSET:
            field_dict["created_by_id"] = created_by_id
        if war_rooms_turned_on is not UNSET:
            field_dict["war_rooms_turned_on"] = war_rooms_turned_on

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.playbook_response_trigger_conditions_type_0 import (
            PlaybookResponseTriggerConditionsType0,
        )

        d = dict(src_dict)
        created_at = d.pop("created_at")

        def _parse_description(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        description = _parse_description(d.pop("description"))

        id = d.pop("id")

        is_active = d.pop("is_active")

        name = d.pop("name")

        organization_id = d.pop("organization_id")

        def _parse_service_id(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        service_id = _parse_service_id(d.pop("service_id"))

        steps = cast(list[Any], d.pop("steps"))

        suppress_default_notifications = d.pop("suppress_default_notifications")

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

        trigger_type = d.pop("trigger_type")

        updated_at = d.pop("updated_at")

        def _parse_created_by_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        created_by_id = _parse_created_by_id(d.pop("created_by_id", UNSET))

        war_rooms_turned_on = d.pop("war_rooms_turned_on", UNSET)

        playbook_response = cls(
            created_at=created_at,
            description=description,
            id=id,
            is_active=is_active,
            name=name,
            organization_id=organization_id,
            service_id=service_id,
            steps=steps,
            suppress_default_notifications=suppress_default_notifications,
            trigger_conditions=trigger_conditions,
            trigger_type=trigger_type,
            updated_at=updated_at,
            created_by_id=created_by_id,
            war_rooms_turned_on=war_rooms_turned_on,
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
