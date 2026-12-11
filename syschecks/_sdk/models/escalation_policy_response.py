from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.escalation_step_response import EscalationStepResponse


T = TypeVar("T", bound="EscalationPolicyResponse")


@_attrs_define
class EscalationPolicyResponse:
    """
    Attributes:
        id (int):
        is_active (bool):
        name (str):
        organization_id (int):
        created_at (None | str | Unset):
        reminder_interval_minutes (int | Unset):  Default: 0.
        steps (list[EscalationStepResponse] | Unset):
        team_id (int | None | Unset):
        team_name (None | str | Unset):
        updated_at (None | str | Unset):
    """

    id: int
    is_active: bool
    name: str
    organization_id: int
    created_at: None | str | Unset = UNSET
    reminder_interval_minutes: int | Unset = 0
    steps: list[EscalationStepResponse] | Unset = UNSET
    team_id: int | None | Unset = UNSET
    team_name: None | str | Unset = UNSET
    updated_at: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        is_active = self.is_active

        name = self.name

        organization_id = self.organization_id

        created_at: None | str | Unset
        if isinstance(self.created_at, Unset):
            created_at = UNSET
        else:
            created_at = self.created_at

        reminder_interval_minutes = self.reminder_interval_minutes

        steps: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.steps, Unset):
            steps = []
            for steps_item_data in self.steps:
                steps_item = steps_item_data.to_dict()
                steps.append(steps_item)

        team_id: int | None | Unset
        if isinstance(self.team_id, Unset):
            team_id = UNSET
        else:
            team_id = self.team_id

        team_name: None | str | Unset
        if isinstance(self.team_name, Unset):
            team_name = UNSET
        else:
            team_name = self.team_name

        updated_at: None | str | Unset
        if isinstance(self.updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = self.updated_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "is_active": is_active,
                "name": name,
                "organization_id": organization_id,
            }
        )
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if reminder_interval_minutes is not UNSET:
            field_dict["reminder_interval_minutes"] = reminder_interval_minutes
        if steps is not UNSET:
            field_dict["steps"] = steps
        if team_id is not UNSET:
            field_dict["team_id"] = team_id
        if team_name is not UNSET:
            field_dict["team_name"] = team_name
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.escalation_step_response import EscalationStepResponse

        d = dict(src_dict)
        id = d.pop("id")

        is_active = d.pop("is_active")

        name = d.pop("name")

        organization_id = d.pop("organization_id")

        def _parse_created_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        created_at = _parse_created_at(d.pop("created_at", UNSET))

        reminder_interval_minutes = d.pop("reminder_interval_minutes", UNSET)

        _steps = d.pop("steps", UNSET)
        steps: list[EscalationStepResponse] | Unset = UNSET
        if _steps is not UNSET:
            steps = []
            for steps_item_data in _steps:
                steps_item = EscalationStepResponse.from_dict(steps_item_data)

                steps.append(steps_item)

        def _parse_team_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        team_id = _parse_team_id(d.pop("team_id", UNSET))

        def _parse_team_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        team_name = _parse_team_name(d.pop("team_name", UNSET))

        def _parse_updated_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        updated_at = _parse_updated_at(d.pop("updated_at", UNSET))

        escalation_policy_response = cls(
            id=id,
            is_active=is_active,
            name=name,
            organization_id=organization_id,
            created_at=created_at,
            reminder_interval_minutes=reminder_interval_minutes,
            steps=steps,
            team_id=team_id,
            team_name=team_name,
            updated_at=updated_at,
        )

        escalation_policy_response.additional_properties = d
        return escalation_policy_response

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
