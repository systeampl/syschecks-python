from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.playbook_conditions import PlaybookConditions
    from ..models.playbook_step_schema import PlaybookStepSchema


T = TypeVar("T", bound="PlaybookCreate")


@_attrs_define
class PlaybookCreate:
    """
    Attributes:
        name (str):
        trigger_type (str):
        description (None | str | Unset):
        is_active (bool | Unset):  Default: True.
        service_id (int | None | Unset):
        steps (list[PlaybookStepSchema] | Unset):
        suppress_default_notifications (bool | Unset):  Default: False.
        trigger_conditions (None | PlaybookConditions | Unset):
    """

    name: str
    trigger_type: str
    description: None | str | Unset = UNSET
    is_active: bool | Unset = True
    service_id: int | None | Unset = UNSET
    steps: list[PlaybookStepSchema] | Unset = UNSET
    suppress_default_notifications: bool | Unset = False
    trigger_conditions: None | PlaybookConditions | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.playbook_conditions import PlaybookConditions

        name = self.name

        trigger_type = self.trigger_type

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        is_active = self.is_active

        service_id: int | None | Unset
        if isinstance(self.service_id, Unset):
            service_id = UNSET
        else:
            service_id = self.service_id

        steps: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.steps, Unset):
            steps = []
            for steps_item_data in self.steps:
                steps_item = steps_item_data.to_dict()
                steps.append(steps_item)

        suppress_default_notifications = self.suppress_default_notifications

        trigger_conditions: dict[str, Any] | None | Unset
        if isinstance(self.trigger_conditions, Unset):
            trigger_conditions = UNSET
        elif isinstance(self.trigger_conditions, PlaybookConditions):
            trigger_conditions = self.trigger_conditions.to_dict()
        else:
            trigger_conditions = self.trigger_conditions

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "trigger_type": trigger_type,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if is_active is not UNSET:
            field_dict["is_active"] = is_active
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

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.playbook_conditions import PlaybookConditions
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

        is_active = d.pop("is_active", UNSET)

        def _parse_service_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        service_id = _parse_service_id(d.pop("service_id", UNSET))

        _steps = d.pop("steps", UNSET)
        steps: list[PlaybookStepSchema] | Unset = UNSET
        if _steps is not UNSET:
            steps = []
            for steps_item_data in _steps:
                steps_item = PlaybookStepSchema.from_dict(steps_item_data)

                steps.append(steps_item)

        suppress_default_notifications = d.pop("suppress_default_notifications", UNSET)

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

        playbook_create = cls(
            name=name,
            trigger_type=trigger_type,
            description=description,
            is_active=is_active,
            service_id=service_id,
            steps=steps,
            suppress_default_notifications=suppress_default_notifications,
            trigger_conditions=trigger_conditions,
        )

        return playbook_create
