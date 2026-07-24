from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.playbook_create_trigger_conditions_type_0 import (
        PlaybookCreateTriggerConditionsType0,
    )
    from ..models.playbook_step_schema import PlaybookStepSchema


T = TypeVar("T", bound="PlaybookCreate")


@_attrs_define
class PlaybookCreate:
    """
    Attributes:
        name (str):
        trigger_type (str):
        description (None | str | Unset):
        trigger_conditions (None | PlaybookCreateTriggerConditionsType0 | Unset):
        service_id (int | None | Unset):
        suppress_default_notifications (bool | Unset):  Default: False.
        steps (list[PlaybookStepSchema] | Unset):
    """

    name: str
    trigger_type: str
    description: None | str | Unset = UNSET
    trigger_conditions: None | PlaybookCreateTriggerConditionsType0 | Unset = UNSET
    service_id: int | None | Unset = UNSET
    suppress_default_notifications: bool | Unset = False
    steps: list[PlaybookStepSchema] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.playbook_create_trigger_conditions_type_0 import (
            PlaybookCreateTriggerConditionsType0,
        )

        name = self.name

        trigger_type = self.trigger_type

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        trigger_conditions: dict[str, Any] | None | Unset
        if isinstance(self.trigger_conditions, Unset):
            trigger_conditions = UNSET
        elif isinstance(self.trigger_conditions, PlaybookCreateTriggerConditionsType0):
            trigger_conditions = self.trigger_conditions.to_dict()
        else:
            trigger_conditions = self.trigger_conditions

        service_id: int | None | Unset
        if isinstance(self.service_id, Unset):
            service_id = UNSET
        else:
            service_id = self.service_id

        suppress_default_notifications = self.suppress_default_notifications

        steps: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.steps, Unset):
            steps = []
            for steps_item_data in self.steps:
                steps_item = steps_item_data.to_dict()
                steps.append(steps_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "trigger_type": trigger_type,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if trigger_conditions is not UNSET:
            field_dict["trigger_conditions"] = trigger_conditions
        if service_id is not UNSET:
            field_dict["service_id"] = service_id
        if suppress_default_notifications is not UNSET:
            field_dict["suppress_default_notifications"] = (
                suppress_default_notifications
            )
        if steps is not UNSET:
            field_dict["steps"] = steps

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.playbook_create_trigger_conditions_type_0 import (
            PlaybookCreateTriggerConditionsType0,
        )
        from ..models.playbook_step_schema import PlaybookStepSchema

        d = dict(src_dict)
        name = d.pop("name")

        trigger_type = d.pop("trigger_type")

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_trigger_conditions(
            data: object,
        ) -> None | PlaybookCreateTriggerConditionsType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                trigger_conditions_type_0 = (
                    PlaybookCreateTriggerConditionsType0.from_dict(data)
                )

                return trigger_conditions_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PlaybookCreateTriggerConditionsType0 | Unset, data)

        trigger_conditions = _parse_trigger_conditions(
            d.pop("trigger_conditions", UNSET)
        )

        def _parse_service_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        service_id = _parse_service_id(d.pop("service_id", UNSET))

        suppress_default_notifications = d.pop("suppress_default_notifications", UNSET)

        _steps = d.pop("steps", UNSET)
        steps: list[PlaybookStepSchema] | Unset = UNSET
        if _steps is not UNSET:
            steps = []
            for steps_item_data in _steps:
                steps_item = PlaybookStepSchema.from_dict(steps_item_data)

                steps.append(steps_item)

        playbook_create = cls(
            name=name,
            trigger_type=trigger_type,
            description=description,
            trigger_conditions=trigger_conditions,
            service_id=service_id,
            suppress_default_notifications=suppress_default_notifications,
            steps=steps,
        )

        playbook_create.additional_properties = d
        return playbook_create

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
