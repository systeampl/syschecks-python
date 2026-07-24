from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.playbook_step_schema import PlaybookStepSchema
    from ..models.playbook_update_trigger_conditions_type_0 import (
        PlaybookUpdateTriggerConditionsType0,
    )


T = TypeVar("T", bound="PlaybookUpdate")


@_attrs_define
class PlaybookUpdate:
    """
    Attributes:
        name (None | str | Unset):
        description (None | str | Unset):
        is_active (bool | None | Unset):
        trigger_type (None | str | Unset):
        trigger_conditions (None | PlaybookUpdateTriggerConditionsType0 | Unset):
        service_id (int | None | Unset):
        suppress_default_notifications (bool | None | Unset):
        steps (list[PlaybookStepSchema] | None | Unset):
    """

    name: None | str | Unset = UNSET
    description: None | str | Unset = UNSET
    is_active: bool | None | Unset = UNSET
    trigger_type: None | str | Unset = UNSET
    trigger_conditions: None | PlaybookUpdateTriggerConditionsType0 | Unset = UNSET
    service_id: int | None | Unset = UNSET
    suppress_default_notifications: bool | None | Unset = UNSET
    steps: list[PlaybookStepSchema] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.playbook_update_trigger_conditions_type_0 import (
            PlaybookUpdateTriggerConditionsType0,
        )

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        is_active: bool | None | Unset
        if isinstance(self.is_active, Unset):
            is_active = UNSET
        else:
            is_active = self.is_active

        trigger_type: None | str | Unset
        if isinstance(self.trigger_type, Unset):
            trigger_type = UNSET
        else:
            trigger_type = self.trigger_type

        trigger_conditions: dict[str, Any] | None | Unset
        if isinstance(self.trigger_conditions, Unset):
            trigger_conditions = UNSET
        elif isinstance(self.trigger_conditions, PlaybookUpdateTriggerConditionsType0):
            trigger_conditions = self.trigger_conditions.to_dict()
        else:
            trigger_conditions = self.trigger_conditions

        service_id: int | None | Unset
        if isinstance(self.service_id, Unset):
            service_id = UNSET
        else:
            service_id = self.service_id

        suppress_default_notifications: bool | None | Unset
        if isinstance(self.suppress_default_notifications, Unset):
            suppress_default_notifications = UNSET
        else:
            suppress_default_notifications = self.suppress_default_notifications

        steps: list[dict[str, Any]] | None | Unset
        if isinstance(self.steps, Unset):
            steps = UNSET
        elif isinstance(self.steps, list):
            steps = []
            for steps_type_0_item_data in self.steps:
                steps_type_0_item = steps_type_0_item_data.to_dict()
                steps.append(steps_type_0_item)

        else:
            steps = self.steps

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if is_active is not UNSET:
            field_dict["is_active"] = is_active
        if trigger_type is not UNSET:
            field_dict["trigger_type"] = trigger_type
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
        from ..models.playbook_step_schema import PlaybookStepSchema
        from ..models.playbook_update_trigger_conditions_type_0 import (
            PlaybookUpdateTriggerConditionsType0,
        )

        d = dict(src_dict)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_is_active(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_active = _parse_is_active(d.pop("is_active", UNSET))

        def _parse_trigger_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        trigger_type = _parse_trigger_type(d.pop("trigger_type", UNSET))

        def _parse_trigger_conditions(
            data: object,
        ) -> None | PlaybookUpdateTriggerConditionsType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                trigger_conditions_type_0 = (
                    PlaybookUpdateTriggerConditionsType0.from_dict(data)
                )

                return trigger_conditions_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PlaybookUpdateTriggerConditionsType0 | Unset, data)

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

        def _parse_suppress_default_notifications(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        suppress_default_notifications = _parse_suppress_default_notifications(
            d.pop("suppress_default_notifications", UNSET)
        )

        def _parse_steps(data: object) -> list[PlaybookStepSchema] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                steps_type_0 = []
                _steps_type_0 = data
                for steps_type_0_item_data in _steps_type_0:
                    steps_type_0_item = PlaybookStepSchema.from_dict(
                        steps_type_0_item_data
                    )

                    steps_type_0.append(steps_type_0_item)

                return steps_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[PlaybookStepSchema] | None | Unset, data)

        steps = _parse_steps(d.pop("steps", UNSET))

        playbook_update = cls(
            name=name,
            description=description,
            is_active=is_active,
            trigger_type=trigger_type,
            trigger_conditions=trigger_conditions,
            service_id=service_id,
            suppress_default_notifications=suppress_default_notifications,
            steps=steps,
        )

        playbook_update.additional_properties = d
        return playbook_update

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
