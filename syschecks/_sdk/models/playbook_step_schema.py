from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.playbook_condition import PlaybookCondition
    from ..models.playbook_step_schema_config import PlaybookStepSchemaConfig


T = TypeVar("T", bound="PlaybookStepSchema")


@_attrs_define
class PlaybookStepSchema:
    """
    Attributes:
        step_order (int):
        name (str):
        action_type (str):
        config (PlaybookStepSchemaConfig | Unset):
        conditions (list[PlaybookCondition] | None | Unset):
        parallel_group (None | str | Unset):
        is_manual (bool | Unset):  Default: False.
        timeout_seconds (int | Unset):  Default: 30.
    """

    step_order: int
    name: str
    action_type: str
    config: PlaybookStepSchemaConfig | Unset = UNSET
    conditions: list[PlaybookCondition] | None | Unset = UNSET
    parallel_group: None | str | Unset = UNSET
    is_manual: bool | Unset = False
    timeout_seconds: int | Unset = 30
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        step_order = self.step_order

        name = self.name

        action_type = self.action_type

        config: dict[str, Any] | Unset = UNSET
        if not isinstance(self.config, Unset):
            config = self.config.to_dict()

        conditions: list[dict[str, Any]] | None | Unset
        if isinstance(self.conditions, Unset):
            conditions = UNSET
        elif isinstance(self.conditions, list):
            conditions = []
            for conditions_type_0_item_data in self.conditions:
                conditions_type_0_item = conditions_type_0_item_data.to_dict()
                conditions.append(conditions_type_0_item)

        else:
            conditions = self.conditions

        parallel_group: None | str | Unset
        if isinstance(self.parallel_group, Unset):
            parallel_group = UNSET
        else:
            parallel_group = self.parallel_group

        is_manual = self.is_manual

        timeout_seconds = self.timeout_seconds

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "step_order": step_order,
                "name": name,
                "action_type": action_type,
            }
        )
        if config is not UNSET:
            field_dict["config"] = config
        if conditions is not UNSET:
            field_dict["conditions"] = conditions
        if parallel_group is not UNSET:
            field_dict["parallel_group"] = parallel_group
        if is_manual is not UNSET:
            field_dict["is_manual"] = is_manual
        if timeout_seconds is not UNSET:
            field_dict["timeout_seconds"] = timeout_seconds

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.playbook_condition import PlaybookCondition
        from ..models.playbook_step_schema_config import PlaybookStepSchemaConfig

        d = dict(src_dict)
        step_order = d.pop("step_order")

        name = d.pop("name")

        action_type = d.pop("action_type")

        _config = d.pop("config", UNSET)
        config: PlaybookStepSchemaConfig | Unset
        if isinstance(_config, Unset):
            config = UNSET
        else:
            config = PlaybookStepSchemaConfig.from_dict(_config)

        def _parse_conditions(data: object) -> list[PlaybookCondition] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                conditions_type_0 = []
                _conditions_type_0 = data
                for conditions_type_0_item_data in _conditions_type_0:
                    conditions_type_0_item = PlaybookCondition.from_dict(
                        conditions_type_0_item_data
                    )

                    conditions_type_0.append(conditions_type_0_item)

                return conditions_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[PlaybookCondition] | None | Unset, data)

        conditions = _parse_conditions(d.pop("conditions", UNSET))

        def _parse_parallel_group(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        parallel_group = _parse_parallel_group(d.pop("parallel_group", UNSET))

        is_manual = d.pop("is_manual", UNSET)

        timeout_seconds = d.pop("timeout_seconds", UNSET)

        playbook_step_schema = cls(
            step_order=step_order,
            name=name,
            action_type=action_type,
            config=config,
            conditions=conditions,
            parallel_group=parallel_group,
            is_manual=is_manual,
            timeout_seconds=timeout_seconds,
        )

        playbook_step_schema.additional_properties = d
        return playbook_step_schema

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
