from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.playbook_conditions_logic import PlaybookConditionsLogic
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.playbook_condition import PlaybookCondition


T = TypeVar("T", bound="PlaybookConditions")


@_attrs_define
class PlaybookConditions:
    """
    Attributes:
        conditions (list[PlaybookCondition] | Unset):
        logic (PlaybookConditionsLogic | Unset):  Default: PlaybookConditionsLogic.AND.
    """

    conditions: list[PlaybookCondition] | Unset = UNSET
    logic: PlaybookConditionsLogic | Unset = PlaybookConditionsLogic.AND

    def to_dict(self) -> dict[str, Any]:
        conditions: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.conditions, Unset):
            conditions = []
            for conditions_item_data in self.conditions:
                conditions_item = conditions_item_data.to_dict()
                conditions.append(conditions_item)

        logic: str | Unset = UNSET
        if not isinstance(self.logic, Unset):
            logic = self.logic.value

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if conditions is not UNSET:
            field_dict["conditions"] = conditions
        if logic is not UNSET:
            field_dict["logic"] = logic

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.playbook_condition import PlaybookCondition

        d = dict(src_dict)
        _conditions = d.pop("conditions", UNSET)
        conditions: list[PlaybookCondition] | Unset = UNSET
        if _conditions is not UNSET:
            conditions = []
            for conditions_item_data in _conditions:
                conditions_item = PlaybookCondition.from_dict(conditions_item_data)

                conditions.append(conditions_item)

        _logic = d.pop("logic", UNSET)
        logic: PlaybookConditionsLogic | Unset
        if isinstance(_logic, Unset):
            logic = UNSET
        else:
            logic = PlaybookConditionsLogic(_logic)

        playbook_conditions = cls(
            conditions=conditions,
            logic=logic,
        )

        return playbook_conditions
