from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.check_result_item_details_type_0 import CheckResultItemDetailsType0


T = TypeVar("T", bound="CheckResultItem")


@_attrs_define
class CheckResultItem:
    """
    Attributes:
        check_id (int):
        status (str):
        response_time (int | None | Unset):
        error_message (None | str | Unset):
        details (CheckResultItemDetailsType0 | None | Unset):
        executed_at (datetime.datetime | None | Unset):
    """

    check_id: int
    status: str
    response_time: int | None | Unset = UNSET
    error_message: None | str | Unset = UNSET
    details: CheckResultItemDetailsType0 | None | Unset = UNSET
    executed_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.check_result_item_details_type_0 import (
            CheckResultItemDetailsType0,
        )

        check_id = self.check_id

        status = self.status

        response_time: int | None | Unset
        if isinstance(self.response_time, Unset):
            response_time = UNSET
        else:
            response_time = self.response_time

        error_message: None | str | Unset
        if isinstance(self.error_message, Unset):
            error_message = UNSET
        else:
            error_message = self.error_message

        details: dict[str, Any] | None | Unset
        if isinstance(self.details, Unset):
            details = UNSET
        elif isinstance(self.details, CheckResultItemDetailsType0):
            details = self.details.to_dict()
        else:
            details = self.details

        executed_at: None | str | Unset
        if isinstance(self.executed_at, Unset):
            executed_at = UNSET
        elif isinstance(self.executed_at, datetime.datetime):
            executed_at = self.executed_at.isoformat()
        else:
            executed_at = self.executed_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "check_id": check_id,
                "status": status,
            }
        )
        if response_time is not UNSET:
            field_dict["response_time"] = response_time
        if error_message is not UNSET:
            field_dict["error_message"] = error_message
        if details is not UNSET:
            field_dict["details"] = details
        if executed_at is not UNSET:
            field_dict["executed_at"] = executed_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.check_result_item_details_type_0 import (
            CheckResultItemDetailsType0,
        )

        d = dict(src_dict)
        check_id = d.pop("check_id")

        status = d.pop("status")

        def _parse_response_time(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        response_time = _parse_response_time(d.pop("response_time", UNSET))

        def _parse_error_message(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        error_message = _parse_error_message(d.pop("error_message", UNSET))

        def _parse_details(data: object) -> CheckResultItemDetailsType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                details_type_0 = CheckResultItemDetailsType0.from_dict(data)

                return details_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CheckResultItemDetailsType0 | None | Unset, data)

        details = _parse_details(d.pop("details", UNSET))

        def _parse_executed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                executed_at_type_0 = isoparse(data)

                return executed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        executed_at = _parse_executed_at(d.pop("executed_at", UNSET))

        check_result_item = cls(
            check_id=check_id,
            status=status,
            response_time=response_time,
            error_message=error_message,
            details=details,
            executed_at=executed_at,
        )

        check_result_item.additional_properties = d
        return check_result_item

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
