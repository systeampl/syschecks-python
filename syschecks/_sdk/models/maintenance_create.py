from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.affected_component_in import AffectedComponentIn


T = TypeVar("T", bound="MaintenanceCreate")


@_attrs_define
class MaintenanceCreate:
    """
    Attributes:
        scheduled_end (str):
        scheduled_start (str):
        title (str):
        affected_components (list[AffectedComponentIn] | None | Unset):
        affected_systems (None | str | Unset):
        auto_complete (bool | Unset):  Default: True.
        auto_start (bool | Unset):  Default: True.
        check_ids (list[int] | None | Unset):
        description (None | str | Unset):
        notify_before_minutes (int | None | Unset):
        notify_subscribers (bool | Unset):  Default: True.
    """

    scheduled_end: str
    scheduled_start: str
    title: str
    affected_components: list[AffectedComponentIn] | None | Unset = UNSET
    affected_systems: None | str | Unset = UNSET
    auto_complete: bool | Unset = True
    auto_start: bool | Unset = True
    check_ids: list[int] | None | Unset = UNSET
    description: None | str | Unset = UNSET
    notify_before_minutes: int | None | Unset = UNSET
    notify_subscribers: bool | Unset = True
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        scheduled_end = self.scheduled_end

        scheduled_start = self.scheduled_start

        title = self.title

        affected_components: list[dict[str, Any]] | None | Unset
        if isinstance(self.affected_components, Unset):
            affected_components = UNSET
        elif isinstance(self.affected_components, list):
            affected_components = []
            for affected_components_type_0_item_data in self.affected_components:
                affected_components_type_0_item = (
                    affected_components_type_0_item_data.to_dict()
                )
                affected_components.append(affected_components_type_0_item)

        else:
            affected_components = self.affected_components

        affected_systems: None | str | Unset
        if isinstance(self.affected_systems, Unset):
            affected_systems = UNSET
        else:
            affected_systems = self.affected_systems

        auto_complete = self.auto_complete

        auto_start = self.auto_start

        check_ids: list[int] | None | Unset
        if isinstance(self.check_ids, Unset):
            check_ids = UNSET
        elif isinstance(self.check_ids, list):
            check_ids = self.check_ids

        else:
            check_ids = self.check_ids

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        notify_before_minutes: int | None | Unset
        if isinstance(self.notify_before_minutes, Unset):
            notify_before_minutes = UNSET
        else:
            notify_before_minutes = self.notify_before_minutes

        notify_subscribers = self.notify_subscribers

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "scheduled_end": scheduled_end,
                "scheduled_start": scheduled_start,
                "title": title,
            }
        )
        if affected_components is not UNSET:
            field_dict["affected_components"] = affected_components
        if affected_systems is not UNSET:
            field_dict["affected_systems"] = affected_systems
        if auto_complete is not UNSET:
            field_dict["auto_complete"] = auto_complete
        if auto_start is not UNSET:
            field_dict["auto_start"] = auto_start
        if check_ids is not UNSET:
            field_dict["check_ids"] = check_ids
        if description is not UNSET:
            field_dict["description"] = description
        if notify_before_minutes is not UNSET:
            field_dict["notify_before_minutes"] = notify_before_minutes
        if notify_subscribers is not UNSET:
            field_dict["notify_subscribers"] = notify_subscribers

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.affected_component_in import AffectedComponentIn

        d = dict(src_dict)
        scheduled_end = d.pop("scheduled_end")

        scheduled_start = d.pop("scheduled_start")

        title = d.pop("title")

        def _parse_affected_components(
            data: object,
        ) -> list[AffectedComponentIn] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                affected_components_type_0 = []
                _affected_components_type_0 = data
                for affected_components_type_0_item_data in _affected_components_type_0:
                    affected_components_type_0_item = AffectedComponentIn.from_dict(
                        affected_components_type_0_item_data
                    )

                    affected_components_type_0.append(affected_components_type_0_item)

                return affected_components_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[AffectedComponentIn] | None | Unset, data)

        affected_components = _parse_affected_components(
            d.pop("affected_components", UNSET)
        )

        def _parse_affected_systems(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        affected_systems = _parse_affected_systems(d.pop("affected_systems", UNSET))

        auto_complete = d.pop("auto_complete", UNSET)

        auto_start = d.pop("auto_start", UNSET)

        def _parse_check_ids(data: object) -> list[int] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                check_ids_type_0 = cast(list[int], data)

                return check_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int] | None | Unset, data)

        check_ids = _parse_check_ids(d.pop("check_ids", UNSET))

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_notify_before_minutes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        notify_before_minutes = _parse_notify_before_minutes(
            d.pop("notify_before_minutes", UNSET)
        )

        notify_subscribers = d.pop("notify_subscribers", UNSET)

        maintenance_create = cls(
            scheduled_end=scheduled_end,
            scheduled_start=scheduled_start,
            title=title,
            affected_components=affected_components,
            affected_systems=affected_systems,
            auto_complete=auto_complete,
            auto_start=auto_start,
            check_ids=check_ids,
            description=description,
            notify_before_minutes=notify_before_minutes,
            notify_subscribers=notify_subscribers,
        )

        maintenance_create.additional_properties = d
        return maintenance_create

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
