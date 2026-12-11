from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.affected_component_in import AffectedComponentIn


T = TypeVar("T", bound="MaintenanceEdit")


@_attrs_define
class MaintenanceEdit:
    """
    Attributes:
        affected_components (list[AffectedComponentIn] | None | Unset):
        affected_systems (None | str | Unset):
        auto_complete (bool | None | Unset):
        auto_start (bool | None | Unset):
        check_ids (list[int] | None | Unset):
        description (None | str | Unset):
        notify_before_minutes (int | None | Unset):
        notify_subscribers (bool | None | Unset):
        scheduled_end (None | str | Unset):
        scheduled_start (None | str | Unset):
        title (None | str | Unset):
    """

    affected_components: list[AffectedComponentIn] | None | Unset = UNSET
    affected_systems: None | str | Unset = UNSET
    auto_complete: bool | None | Unset = UNSET
    auto_start: bool | None | Unset = UNSET
    check_ids: list[int] | None | Unset = UNSET
    description: None | str | Unset = UNSET
    notify_before_minutes: int | None | Unset = UNSET
    notify_subscribers: bool | None | Unset = UNSET
    scheduled_end: None | str | Unset = UNSET
    scheduled_start: None | str | Unset = UNSET
    title: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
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

        auto_complete: bool | None | Unset
        if isinstance(self.auto_complete, Unset):
            auto_complete = UNSET
        else:
            auto_complete = self.auto_complete

        auto_start: bool | None | Unset
        if isinstance(self.auto_start, Unset):
            auto_start = UNSET
        else:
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

        notify_subscribers: bool | None | Unset
        if isinstance(self.notify_subscribers, Unset):
            notify_subscribers = UNSET
        else:
            notify_subscribers = self.notify_subscribers

        scheduled_end: None | str | Unset
        if isinstance(self.scheduled_end, Unset):
            scheduled_end = UNSET
        else:
            scheduled_end = self.scheduled_end

        scheduled_start: None | str | Unset
        if isinstance(self.scheduled_start, Unset):
            scheduled_start = UNSET
        else:
            scheduled_start = self.scheduled_start

        title: None | str | Unset
        if isinstance(self.title, Unset):
            title = UNSET
        else:
            title = self.title

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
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
        if scheduled_end is not UNSET:
            field_dict["scheduled_end"] = scheduled_end
        if scheduled_start is not UNSET:
            field_dict["scheduled_start"] = scheduled_start
        if title is not UNSET:
            field_dict["title"] = title

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.affected_component_in import AffectedComponentIn

        d = dict(src_dict)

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

        def _parse_auto_complete(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        auto_complete = _parse_auto_complete(d.pop("auto_complete", UNSET))

        def _parse_auto_start(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        auto_start = _parse_auto_start(d.pop("auto_start", UNSET))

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

        def _parse_notify_subscribers(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        notify_subscribers = _parse_notify_subscribers(
            d.pop("notify_subscribers", UNSET)
        )

        def _parse_scheduled_end(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        scheduled_end = _parse_scheduled_end(d.pop("scheduled_end", UNSET))

        def _parse_scheduled_start(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        scheduled_start = _parse_scheduled_start(d.pop("scheduled_start", UNSET))

        def _parse_title(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        title = _parse_title(d.pop("title", UNSET))

        maintenance_edit = cls(
            affected_components=affected_components,
            affected_systems=affected_systems,
            auto_complete=auto_complete,
            auto_start=auto_start,
            check_ids=check_ids,
            description=description,
            notify_before_minutes=notify_before_minutes,
            notify_subscribers=notify_subscribers,
            scheduled_end=scheduled_end,
            scheduled_start=scheduled_start,
            title=title,
        )

        maintenance_edit.additional_properties = d
        return maintenance_edit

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
