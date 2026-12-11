from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.escalation_step_schema import EscalationStepSchema


T = TypeVar("T", bound="EscalationPolicyUpdate")


@_attrs_define
class EscalationPolicyUpdate:
    """
    Attributes:
        is_active (bool | None | Unset):
        name (None | str | Unset):
        reminder_interval_minutes (int | None | Unset):
        steps (list[EscalationStepSchema] | None | Unset):
    """

    is_active: bool | None | Unset = UNSET
    name: None | str | Unset = UNSET
    reminder_interval_minutes: int | None | Unset = UNSET
    steps: list[EscalationStepSchema] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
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

        reminder_interval_minutes: int | None | Unset
        if isinstance(self.reminder_interval_minutes, Unset):
            reminder_interval_minutes = UNSET
        else:
            reminder_interval_minutes = self.reminder_interval_minutes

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
        if is_active is not UNSET:
            field_dict["is_active"] = is_active
        if name is not UNSET:
            field_dict["name"] = name
        if reminder_interval_minutes is not UNSET:
            field_dict["reminder_interval_minutes"] = reminder_interval_minutes
        if steps is not UNSET:
            field_dict["steps"] = steps

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.escalation_step_schema import EscalationStepSchema

        d = dict(src_dict)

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

        def _parse_reminder_interval_minutes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        reminder_interval_minutes = _parse_reminder_interval_minutes(
            d.pop("reminder_interval_minutes", UNSET)
        )

        def _parse_steps(data: object) -> list[EscalationStepSchema] | None | Unset:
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
                    steps_type_0_item = EscalationStepSchema.from_dict(
                        steps_type_0_item_data
                    )

                    steps_type_0.append(steps_type_0_item)

                return steps_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[EscalationStepSchema] | None | Unset, data)

        steps = _parse_steps(d.pop("steps", UNSET))

        escalation_policy_update = cls(
            is_active=is_active,
            name=name,
            reminder_interval_minutes=reminder_interval_minutes,
            steps=steps,
        )

        escalation_policy_update.additional_properties = d
        return escalation_policy_update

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
