from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="ResourceAssign")


@_attrs_define
class ResourceAssign:
    """
    Attributes:
        integration_key_ids (list[int] | Unset):
        policy_ids (list[int] | Unset):
        project_ids (list[int] | Unset):
        schedule_ids (list[int] | Unset):
    """

    integration_key_ids: list[int] | Unset = UNSET
    policy_ids: list[int] | Unset = UNSET
    project_ids: list[int] | Unset = UNSET
    schedule_ids: list[int] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        integration_key_ids: list[int] | Unset = UNSET
        if not isinstance(self.integration_key_ids, Unset):
            integration_key_ids = self.integration_key_ids

        policy_ids: list[int] | Unset = UNSET
        if not isinstance(self.policy_ids, Unset):
            policy_ids = self.policy_ids

        project_ids: list[int] | Unset = UNSET
        if not isinstance(self.project_ids, Unset):
            project_ids = self.project_ids

        schedule_ids: list[int] | Unset = UNSET
        if not isinstance(self.schedule_ids, Unset):
            schedule_ids = self.schedule_ids

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if integration_key_ids is not UNSET:
            field_dict["integration_key_ids"] = integration_key_ids
        if policy_ids is not UNSET:
            field_dict["policy_ids"] = policy_ids
        if project_ids is not UNSET:
            field_dict["project_ids"] = project_ids
        if schedule_ids is not UNSET:
            field_dict["schedule_ids"] = schedule_ids

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        integration_key_ids = cast(list[int], d.pop("integration_key_ids", UNSET))

        policy_ids = cast(list[int], d.pop("policy_ids", UNSET))

        project_ids = cast(list[int], d.pop("project_ids", UNSET))

        schedule_ids = cast(list[int], d.pop("schedule_ids", UNSET))

        resource_assign = cls(
            integration_key_ids=integration_key_ids,
            policy_ids=policy_ids,
            project_ids=project_ids,
            schedule_ids=schedule_ids,
        )

        resource_assign.additional_properties = d
        return resource_assign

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
