from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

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
        is_active (bool):
        name (str):
        organization_id (int):
        rotation_type (str):
        timezone (str):
        created_at (None | str | Unset):
        created_by_id (int | None | Unset):
        current_oncall (None | OncallScheduleCurrentUserResponse | Unset):
        layers (list[OncallScheduleLayerResponse] | Unset):
        overrides (list[OncallScheduleOverrideResponse] | None | Unset):
        participants (list[OncallScheduleParticipantResponse] | Unset):
        rotation_end (None | str | Unset):
        rotation_length (int | None | Unset):
        rotation_start (None | str | Unset):
        rotation_unit (None | str | Unset):
        team_id (int | None | Unset):
        team_name (None | str | Unset):
        updated_at (None | str | Unset):
    """

    id: int
    is_active: bool
    name: str
    organization_id: int
    rotation_type: str
    timezone: str
    created_at: None | str | Unset = UNSET
    created_by_id: int | None | Unset = UNSET
    current_oncall: None | OncallScheduleCurrentUserResponse | Unset = UNSET
    layers: list[OncallScheduleLayerResponse] | Unset = UNSET
    overrides: list[OncallScheduleOverrideResponse] | None | Unset = UNSET
    participants: list[OncallScheduleParticipantResponse] | Unset = UNSET
    rotation_end: None | str | Unset = UNSET
    rotation_length: int | None | Unset = UNSET
    rotation_start: None | str | Unset = UNSET
    rotation_unit: None | str | Unset = UNSET
    team_id: int | None | Unset = UNSET
    team_name: None | str | Unset = UNSET
    updated_at: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.oncall_schedule_current_user_response import (
            OncallScheduleCurrentUserResponse,
        )

        id = self.id

        is_active = self.is_active

        name = self.name

        organization_id = self.organization_id

        rotation_type = self.rotation_type

        timezone = self.timezone

        created_at: None | str | Unset
        if isinstance(self.created_at, Unset):
            created_at = UNSET
        else:
            created_at = self.created_at

        created_by_id: int | None | Unset
        if isinstance(self.created_by_id, Unset):
            created_by_id = UNSET
        else:
            created_by_id = self.created_by_id

        current_oncall: dict[str, Any] | None | Unset
        if isinstance(self.current_oncall, Unset):
            current_oncall = UNSET
        elif isinstance(self.current_oncall, OncallScheduleCurrentUserResponse):
            current_oncall = self.current_oncall.to_dict()
        else:
            current_oncall = self.current_oncall

        layers: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.layers, Unset):
            layers = []
            for layers_item_data in self.layers:
                layers_item = layers_item_data.to_dict()
                layers.append(layers_item)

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

        participants: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.participants, Unset):
            participants = []
            for participants_item_data in self.participants:
                participants_item = participants_item_data.to_dict()
                participants.append(participants_item)

        rotation_end: None | str | Unset
        if isinstance(self.rotation_end, Unset):
            rotation_end = UNSET
        else:
            rotation_end = self.rotation_end

        rotation_length: int | None | Unset
        if isinstance(self.rotation_length, Unset):
            rotation_length = UNSET
        else:
            rotation_length = self.rotation_length

        rotation_start: None | str | Unset
        if isinstance(self.rotation_start, Unset):
            rotation_start = UNSET
        else:
            rotation_start = self.rotation_start

        rotation_unit: None | str | Unset
        if isinstance(self.rotation_unit, Unset):
            rotation_unit = UNSET
        else:
            rotation_unit = self.rotation_unit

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
                "rotation_type": rotation_type,
                "timezone": timezone,
            }
        )
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if created_by_id is not UNSET:
            field_dict["created_by_id"] = created_by_id
        if current_oncall is not UNSET:
            field_dict["current_oncall"] = current_oncall
        if layers is not UNSET:
            field_dict["layers"] = layers
        if overrides is not UNSET:
            field_dict["overrides"] = overrides
        if participants is not UNSET:
            field_dict["participants"] = participants
        if rotation_end is not UNSET:
            field_dict["rotation_end"] = rotation_end
        if rotation_length is not UNSET:
            field_dict["rotation_length"] = rotation_length
        if rotation_start is not UNSET:
            field_dict["rotation_start"] = rotation_start
        if rotation_unit is not UNSET:
            field_dict["rotation_unit"] = rotation_unit
        if team_id is not UNSET:
            field_dict["team_id"] = team_id
        if team_name is not UNSET:
            field_dict["team_name"] = team_name
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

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

        is_active = d.pop("is_active")

        name = d.pop("name")

        organization_id = d.pop("organization_id")

        rotation_type = d.pop("rotation_type")

        timezone = d.pop("timezone")

        def _parse_created_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        created_at = _parse_created_at(d.pop("created_at", UNSET))

        def _parse_created_by_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        created_by_id = _parse_created_by_id(d.pop("created_by_id", UNSET))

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

        _layers = d.pop("layers", UNSET)
        layers: list[OncallScheduleLayerResponse] | Unset = UNSET
        if _layers is not UNSET:
            layers = []
            for layers_item_data in _layers:
                layers_item = OncallScheduleLayerResponse.from_dict(layers_item_data)

                layers.append(layers_item)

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

        _participants = d.pop("participants", UNSET)
        participants: list[OncallScheduleParticipantResponse] | Unset = UNSET
        if _participants is not UNSET:
            participants = []
            for participants_item_data in _participants:
                participants_item = OncallScheduleParticipantResponse.from_dict(
                    participants_item_data
                )

                participants.append(participants_item)

        def _parse_rotation_end(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        rotation_end = _parse_rotation_end(d.pop("rotation_end", UNSET))

        def _parse_rotation_length(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        rotation_length = _parse_rotation_length(d.pop("rotation_length", UNSET))

        def _parse_rotation_start(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        rotation_start = _parse_rotation_start(d.pop("rotation_start", UNSET))

        def _parse_rotation_unit(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        rotation_unit = _parse_rotation_unit(d.pop("rotation_unit", UNSET))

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

        oncall_schedule_response = cls(
            id=id,
            is_active=is_active,
            name=name,
            organization_id=organization_id,
            rotation_type=rotation_type,
            timezone=timezone,
            created_at=created_at,
            created_by_id=created_by_id,
            current_oncall=current_oncall,
            layers=layers,
            overrides=overrides,
            participants=participants,
            rotation_end=rotation_end,
            rotation_length=rotation_length,
            rotation_start=rotation_start,
            rotation_unit=rotation_unit,
            team_id=team_id,
            team_name=team_name,
            updated_at=updated_at,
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
