from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.oncall_schedule_current_user_response import (
        OncallScheduleCurrentUserResponse,
    )
    from ..models.oncall_schedule_layer_response import OncallScheduleLayerResponse
    from ..models.oncall_schedule_override_response import (
        OncallScheduleOverrideResponse,
    )
    from ..models.oncall_schedule_participant_response import (
        OncallScheduleParticipantResponse,
    )


T = TypeVar("T", bound="OncallScheduleResponse")


@_attrs_define
class OncallScheduleResponse:
    """
    Attributes:
        id (int):
        organization_id (int):
        name (str):
        timezone (str):
        rotation_type (str):
        is_active (bool):
        created_by_id (int):
        created_at (None | str | Unset):
        updated_at (None | str | Unset):
        team_id (int | None | Unset):
        team_name (None | str | Unset):
        participants (list[OncallScheduleParticipantResponse] | Unset):
        layers (list[OncallScheduleLayerResponse] | Unset):
        current_oncall (None | OncallScheduleCurrentUserResponse | Unset):
        overrides (list[OncallScheduleOverrideResponse] | None | Unset):
    """

    id: int
    organization_id: int
    name: str
    timezone: str
    rotation_type: str
    is_active: bool
    created_by_id: int
    created_at: None | str | Unset = UNSET
    updated_at: None | str | Unset = UNSET
    team_id: int | None | Unset = UNSET
    team_name: None | str | Unset = UNSET
    participants: list[OncallScheduleParticipantResponse] | Unset = UNSET
    layers: list[OncallScheduleLayerResponse] | Unset = UNSET
    current_oncall: None | OncallScheduleCurrentUserResponse | Unset = UNSET
    overrides: list[OncallScheduleOverrideResponse] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.oncall_schedule_current_user_response import (
            OncallScheduleCurrentUserResponse,
        )

        id = self.id

        organization_id = self.organization_id

        name = self.name

        timezone = self.timezone

        rotation_type = self.rotation_type

        is_active = self.is_active

        created_by_id = self.created_by_id

        created_at: None | str | Unset
        if isinstance(self.created_at, Unset):
            created_at = UNSET
        else:
            created_at = self.created_at

        updated_at: None | str | Unset
        if isinstance(self.updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = self.updated_at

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

        participants: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.participants, Unset):
            participants = []
            for participants_item_data in self.participants:
                participants_item = participants_item_data.to_dict()
                participants.append(participants_item)

        layers: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.layers, Unset):
            layers = []
            for layers_item_data in self.layers:
                layers_item = layers_item_data.to_dict()
                layers.append(layers_item)

        current_oncall: dict[str, Any] | None | Unset
        if isinstance(self.current_oncall, Unset):
            current_oncall = UNSET
        elif isinstance(self.current_oncall, OncallScheduleCurrentUserResponse):
            current_oncall = self.current_oncall.to_dict()
        else:
            current_oncall = self.current_oncall

        overrides: list[dict[str, Any]] | None | Unset
        if isinstance(self.overrides, Unset):
            overrides = UNSET
        elif isinstance(self.overrides, list):
            overrides = []
            for overrides_type_0_item_data in self.overrides:
                overrides_type_0_item = overrides_type_0_item_data.to_dict()
                overrides.append(overrides_type_0_item)

        else:
            overrides = self.overrides

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "organization_id": organization_id,
                "name": name,
                "timezone": timezone,
                "rotation_type": rotation_type,
                "is_active": is_active,
                "created_by_id": created_by_id,
            }
        )
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if team_id is not UNSET:
            field_dict["team_id"] = team_id
        if team_name is not UNSET:
            field_dict["team_name"] = team_name
        if participants is not UNSET:
            field_dict["participants"] = participants
        if layers is not UNSET:
            field_dict["layers"] = layers
        if current_oncall is not UNSET:
            field_dict["current_oncall"] = current_oncall
        if overrides is not UNSET:
            field_dict["overrides"] = overrides

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.oncall_schedule_current_user_response import (
            OncallScheduleCurrentUserResponse,
        )
        from ..models.oncall_schedule_layer_response import OncallScheduleLayerResponse
        from ..models.oncall_schedule_override_response import (
            OncallScheduleOverrideResponse,
        )
        from ..models.oncall_schedule_participant_response import (
            OncallScheduleParticipantResponse,
        )

        d = dict(src_dict)
        id = d.pop("id")

        organization_id = d.pop("organization_id")

        name = d.pop("name")

        timezone = d.pop("timezone")

        rotation_type = d.pop("rotation_type")

        is_active = d.pop("is_active")

        created_by_id = d.pop("created_by_id")

        def _parse_created_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        created_at = _parse_created_at(d.pop("created_at", UNSET))

        def _parse_updated_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        updated_at = _parse_updated_at(d.pop("updated_at", UNSET))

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

        _participants = d.pop("participants", UNSET)
        participants: list[OncallScheduleParticipantResponse] | Unset = UNSET
        if _participants is not UNSET:
            participants = []
            for participants_item_data in _participants:
                participants_item = OncallScheduleParticipantResponse.from_dict(
                    participants_item_data
                )

                participants.append(participants_item)

        _layers = d.pop("layers", UNSET)
        layers: list[OncallScheduleLayerResponse] | Unset = UNSET
        if _layers is not UNSET:
            layers = []
            for layers_item_data in _layers:
                layers_item = OncallScheduleLayerResponse.from_dict(layers_item_data)

                layers.append(layers_item)

        def _parse_current_oncall(
            data: object,
        ) -> None | OncallScheduleCurrentUserResponse | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                current_oncall_type_0 = OncallScheduleCurrentUserResponse.from_dict(
                    data
                )

                return current_oncall_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | OncallScheduleCurrentUserResponse | Unset, data)

        current_oncall = _parse_current_oncall(d.pop("current_oncall", UNSET))

        def _parse_overrides(
            data: object,
        ) -> list[OncallScheduleOverrideResponse] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                overrides_type_0 = []
                _overrides_type_0 = data
                for overrides_type_0_item_data in _overrides_type_0:
                    overrides_type_0_item = OncallScheduleOverrideResponse.from_dict(
                        overrides_type_0_item_data
                    )

                    overrides_type_0.append(overrides_type_0_item)

                return overrides_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[OncallScheduleOverrideResponse] | None | Unset, data)

        overrides = _parse_overrides(d.pop("overrides", UNSET))

        oncall_schedule_response = cls(
            id=id,
            organization_id=organization_id,
            name=name,
            timezone=timezone,
            rotation_type=rotation_type,
            is_active=is_active,
            created_by_id=created_by_id,
            created_at=created_at,
            updated_at=updated_at,
            team_id=team_id,
            team_name=team_name,
            participants=participants,
            layers=layers,
            current_oncall=current_oncall,
            overrides=overrides,
        )

        oncall_schedule_response.additional_properties = d
        return oncall_schedule_response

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
