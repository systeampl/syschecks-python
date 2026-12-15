from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.check_run_response_status import CheckRunResponseStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.check_run_result import CheckRunResult


T = TypeVar("T", bound="CheckRunResponse")


@_attrs_define
class CheckRunResponse:
    """GET /api/checks/{id}/runs/{run_id}. result is set only when status is succeeded;
    error only when status is failed or timeout.

        Attributes:
            check_id (int):
            deadline_at (str):
            requested_at (str):
            run_id (str):
            status (CheckRunResponseStatus):
            error (None | str | Unset):
            finished_at (None | str | Unset):
            result (CheckRunResult | None | Unset):
            started_at (None | str | Unset):
    """

    check_id: int
    deadline_at: str
    requested_at: str
    run_id: str
    status: CheckRunResponseStatus
    error: None | str | Unset = UNSET
    finished_at: None | str | Unset = UNSET
    result: CheckRunResult | None | Unset = UNSET
    started_at: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.check_run_result import CheckRunResult

        check_id = self.check_id

        deadline_at = self.deadline_at

        requested_at = self.requested_at

        run_id = self.run_id

        status = self.status.value

        error: None | str | Unset
        if isinstance(self.error, Unset):
            error = UNSET
        else:
            error = self.error

        finished_at: None | str | Unset
        if isinstance(self.finished_at, Unset):
            finished_at = UNSET
        else:
            finished_at = self.finished_at

        result: dict[str, Any] | None | Unset
        if isinstance(self.result, Unset):
            result = UNSET
        elif isinstance(self.result, CheckRunResult):
            result = self.result.to_dict()
        else:
            result = self.result

        started_at: None | str | Unset
        if isinstance(self.started_at, Unset):
            started_at = UNSET
        else:
            started_at = self.started_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "check_id": check_id,
                "deadline_at": deadline_at,
                "requested_at": requested_at,
                "run_id": run_id,
                "status": status,
            }
        )
        if error is not UNSET:
            field_dict["error"] = error
        if finished_at is not UNSET:
            field_dict["finished_at"] = finished_at
        if result is not UNSET:
            field_dict["result"] = result
        if started_at is not UNSET:
            field_dict["started_at"] = started_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.check_run_result import CheckRunResult

        d = dict(src_dict)
        check_id = d.pop("check_id")

        deadline_at = d.pop("deadline_at")

        requested_at = d.pop("requested_at")

        run_id = d.pop("run_id")

        status = CheckRunResponseStatus(d.pop("status"))

        def _parse_error(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        error = _parse_error(d.pop("error", UNSET))

        def _parse_finished_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        finished_at = _parse_finished_at(d.pop("finished_at", UNSET))

        def _parse_result(data: object) -> CheckRunResult | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                result_type_0 = CheckRunResult.from_dict(data)

                return result_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CheckRunResult | None | Unset, data)

        result = _parse_result(d.pop("result", UNSET))

        def _parse_started_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        started_at = _parse_started_at(d.pop("started_at", UNSET))

        check_run_response = cls(
            check_id=check_id,
            deadline_at=deadline_at,
            requested_at=requested_at,
            run_id=run_id,
            status=status,
            error=error,
            finished_at=finished_at,
            result=result,
            started_at=started_at,
        )

        check_run_response.additional_properties = d
        return check_run_response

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
