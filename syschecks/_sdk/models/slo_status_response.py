from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.slo_budget_detail import SLOBudgetDetail
    from ..models.slo_response import SLOResponse


T = TypeVar("T", bound="SLOStatusResponse")


@_attrs_define
class SLOStatusResponse:
    """
    Attributes:
        check_id (int):
        budget (None | SLOBudgetDetail | Unset):
        slo (None | SLOResponse | Unset):
    """

    check_id: int
    budget: None | SLOBudgetDetail | Unset = UNSET
    slo: None | SLOResponse | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.slo_budget_detail import SLOBudgetDetail
        from ..models.slo_response import SLOResponse

        check_id = self.check_id

        budget: dict[str, Any] | None | Unset
        if isinstance(self.budget, Unset):
            budget = UNSET
        elif isinstance(self.budget, SLOBudgetDetail):
            budget = self.budget.to_dict()
        else:
            budget = self.budget

        slo: dict[str, Any] | None | Unset
        if isinstance(self.slo, Unset):
            slo = UNSET
        elif isinstance(self.slo, SLOResponse):
            slo = self.slo.to_dict()
        else:
            slo = self.slo

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "check_id": check_id,
            }
        )
        if budget is not UNSET:
            field_dict["budget"] = budget
        if slo is not UNSET:
            field_dict["slo"] = slo

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.slo_budget_detail import SLOBudgetDetail
        from ..models.slo_response import SLOResponse

        d = dict(src_dict)
        check_id = d.pop("check_id")

        def _parse_budget(data: object) -> None | SLOBudgetDetail | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                budget_type_0 = SLOBudgetDetail.from_dict(data)

                return budget_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SLOBudgetDetail | Unset, data)

        budget = _parse_budget(d.pop("budget", UNSET))

        def _parse_slo(data: object) -> None | SLOResponse | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                slo_type_0 = SLOResponse.from_dict(data)

                return slo_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SLOResponse | Unset, data)

        slo = _parse_slo(d.pop("slo", UNSET))

        slo_status_response = cls(
            check_id=check_id,
            budget=budget,
            slo=slo,
        )

        slo_status_response.additional_properties = d
        return slo_status_response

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
