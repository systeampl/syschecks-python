from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.escalation_step_schema import EscalationStepSchema


T = TypeVar("T", bound="EscalationPolicyCreate")


@_attrs_define
class EscalationPolicyCreate:
    """
    Attributes:
        name (str):
        reminder_interval_minutes (int | Unset):  Default: 0.
        steps (list[EscalationStepSchema] | Unset):
    """

    name: str
    reminder_interval_minutes: int | Unset = 0
    steps: list[EscalationStepSchema] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        reminder_interval_minutes = self.reminder_interval_minutes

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
            }
        )
        if reminder_interval_minutes is not UNSET:
            field_dict["reminder_interval_minutes"] = reminder_interval_minutes
        if steps is not UNSET:
            field_dict["steps"] = steps

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.escalation_step_schema import EscalationStepSchema

        d = dict(src_dict)
        name = d.pop("name")

        reminder_interval_minutes = d.pop("reminder_interval_minutes", UNSET)

        _steps = d.pop("steps", UNSET)
        steps: list[EscalationStepSchema] | Unset = UNSET
        if _steps is not UNSET:
            steps = []
            for steps_item_data in _steps:
                steps_item = EscalationStepSchema.from_dict(steps_item_data)

                steps.append(steps_item)

        escalation_policy_create = cls(
            name=name,
            reminder_interval_minutes=reminder_interval_minutes,
            steps=steps,
        )

        escalation_policy_create.additional_properties = d
        return escalation_policy_create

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
