from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.playbook_conditions import PlaybookConditions
    from ..models.playbook_step_schema import PlaybookStepSchema


T = TypeVar("T", bound="PlaybookUpdate")


@_attrs_define
class PlaybookUpdate:
    """
    Attributes:
        description (None | str | Unset):
        is_active (bool | None | Unset):
        name (None | str | Unset):
        service_id (int | None | Unset):
        steps (list[PlaybookStepSchema] | None | Unset):
        suppress_default_notifications (bool | None | Unset):
        trigger_conditions (None | PlaybookConditions | Unset):
        trigger_type (None | str | Unset):
    """

    description: None | str | Unset = UNSET
    is_active: bool | None | Unset = UNSET
    name: None | str | Unset = UNSET
    service_id: int | None | Unset = UNSET
    steps: list[PlaybookStepSchema] | None | Unset = UNSET
    suppress_default_notifications: bool | None | Unset = UNSET
    trigger_conditions: None | PlaybookConditions | Unset = UNSET
    trigger_type: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.playbook_conditions import PlaybookConditions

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

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        service_id: int | None | Unset
        if isinstance(self.service_id, Unset):
            service_id = UNSET
        else:
            service_id = self.service_id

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

        suppress_default_notifications: bool | None | Unset
        if isinstance(self.suppress_default_notifications, Unset):
            suppress_default_notifications = UNSET
        else:
            suppress_default_notifications = self.suppress_default_notifications

        trigger_conditions: dict[str, Any] | None | Unset
        if isinstance(self.trigger_conditions, Unset):
            trigger_conditions = UNSET
        elif isinstance(self.trigger_conditions, PlaybookConditions):
            trigger_conditions = self.trigger_conditions.to_dict()
        else:
            trigger_conditions = self.trigger_conditions

        trigger_type: None | str | Unset
        if isinstance(self.trigger_type, Unset):
            trigger_type = UNSET
        else:
            trigger_type = self.trigger_type

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if description is not UNSET:
            field_dict["description"] = description
        if is_active is not UNSET:
            field_dict["is_active"] = is_active
        if name is not UNSET:
            field_dict["name"] = name
        if service_id is not UNSET:
            field_dict["service_id"] = service_id
        if steps is not UNSET:
            field_dict["steps"] = steps
        if suppress_default_notifications is not UNSET:
            field_dict["suppress_default_notifications"] = (
                suppress_default_notifications
            )
        if trigger_conditions is not UNSET:
            field_dict["trigger_conditions"] = trigger_conditions
        if trigger_type is not UNSET:
            field_dict["trigger_type"] = trigger_type

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.playbook_conditions import PlaybookConditions
        from ..models.playbook_step_schema import PlaybookStepSchema

        d = dict(src_dict)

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

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_service_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        service_id = _parse_service_id(d.pop("service_id", UNSET))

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

        def _parse_suppress_default_notifications(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        suppress_default_notifications = _parse_suppress_default_notifications(
            d.pop("suppress_default_notifications", UNSET)
        )

        def _parse_trigger_conditions(
            data: object,
        ) -> None | PlaybookConditions | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                trigger_conditions_type_0 = PlaybookConditions.from_dict(data)

                return trigger_conditions_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PlaybookConditions | Unset, data)

        trigger_conditions = _parse_trigger_conditions(
            d.pop("trigger_conditions", UNSET)
        )

        def _parse_trigger_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        trigger_type = _parse_trigger_type(d.pop("trigger_type", UNSET))

        playbook_update = cls(
            description=description,
            is_active=is_active,
            name=name,
            service_id=service_id,
            steps=steps,
            suppress_default_notifications=suppress_default_notifications,
            trigger_conditions=trigger_conditions,
            trigger_type=trigger_type,
        )

        return playbook_update
