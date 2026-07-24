from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="BulkOperationResult")


@_attrs_define
class BulkOperationResult:
    """Result of a bulk operation.

    Attributes:
        success_count (int):
        failed_count (int):
        message (str):
        failed_ids (list[int] | Unset):
    """

    success_count: int
    failed_count: int
    message: str
    failed_ids: list[int] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        success_count = self.success_count

        failed_count = self.failed_count

        message = self.message

        failed_ids: list[int] | Unset = UNSET
        if not isinstance(self.failed_ids, Unset):
            failed_ids = self.failed_ids

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "success_count": success_count,
                "failed_count": failed_count,
                "message": message,
            }
        )
        if failed_ids is not UNSET:
            field_dict["failed_ids"] = failed_ids

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        success_count = d.pop("success_count")

        failed_count = d.pop("failed_count")

        message = d.pop("message")

        failed_ids = cast(list[int], d.pop("failed_ids", UNSET))

        bulk_operation_result = cls(
            success_count=success_count,
            failed_count=failed_count,
            message=message,
            failed_ids=failed_ids,
        )

        bulk_operation_result.additional_properties = d
        return bulk_operation_result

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
