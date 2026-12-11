from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.test_alert_request_extra_details_type_0 import (
        TestAlertRequestExtraDetailsType0,
    )


T = TypeVar("T", bound="TestAlertRequest")


@_attrs_define
class TestAlertRequest:
    """
    Attributes:
        alert_type (str | Unset):  Default: 'status_change'.
        extra_details (None | TestAlertRequestExtraDetailsType0 | Unset):
    """

    alert_type: str | Unset = "status_change"
    extra_details: None | TestAlertRequestExtraDetailsType0 | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.test_alert_request_extra_details_type_0 import (
            TestAlertRequestExtraDetailsType0,
        )

        alert_type = self.alert_type

        extra_details: dict[str, Any] | None | Unset
        if isinstance(self.extra_details, Unset):
            extra_details = UNSET
        elif isinstance(self.extra_details, TestAlertRequestExtraDetailsType0):
            extra_details = self.extra_details.to_dict()
        else:
            extra_details = self.extra_details

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if alert_type is not UNSET:
            field_dict["alert_type"] = alert_type
        if extra_details is not UNSET:
            field_dict["extra_details"] = extra_details

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.test_alert_request_extra_details_type_0 import (
            TestAlertRequestExtraDetailsType0,
        )

        d = dict(src_dict)
        alert_type = d.pop("alert_type", UNSET)

        def _parse_extra_details(
            data: object,
        ) -> None | TestAlertRequestExtraDetailsType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                extra_details_type_0 = TestAlertRequestExtraDetailsType0.from_dict(data)

                return extra_details_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TestAlertRequestExtraDetailsType0 | Unset, data)

        extra_details = _parse_extra_details(d.pop("extra_details", UNSET))

        test_alert_request = cls(
            alert_type=alert_type,
            extra_details=extra_details,
        )

        test_alert_request.additional_properties = d
        return test_alert_request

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
