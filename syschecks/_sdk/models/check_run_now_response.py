from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.check_run_now_response_status import CheckRunNowResponseStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="CheckRunNowResponse")


@_attrs_define
class CheckRunNowResponse:
    """POST /api/checks/{id}/run-now. queued/check_id/check_type are the original fields.

    Attributes:
        check_id (int):
        check_type (str):
        deadline_at (str):
        queued (bool):
        requested_at (str):
        run_id (str):
        status (CheckRunNowResponseStatus):
        locations (int | None | Unset):
    """

    check_id: int
    check_type: str
    deadline_at: str
    queued: bool
    requested_at: str
    run_id: str
    status: CheckRunNowResponseStatus
    locations: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        check_id = self.check_id

        check_type = self.check_type

        deadline_at = self.deadline_at

        queued = self.queued

        requested_at = self.requested_at

        run_id = self.run_id

        status = self.status.value

        locations: int | None | Unset
        if isinstance(self.locations, Unset):
            locations = UNSET
        else:
            locations = self.locations

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "check_id": check_id,
                "check_type": check_type,
                "deadline_at": deadline_at,
                "queued": queued,
                "requested_at": requested_at,
                "run_id": run_id,
                "status": status,
            }
        )
        if locations is not UNSET:
            field_dict["locations"] = locations

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        check_id = d.pop("check_id")

        check_type = d.pop("check_type")

        deadline_at = d.pop("deadline_at")

        queued = d.pop("queued")

        requested_at = d.pop("requested_at")

        run_id = d.pop("run_id")

        status = CheckRunNowResponseStatus(d.pop("status"))

        def _parse_locations(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        locations = _parse_locations(d.pop("locations", UNSET))

        check_run_now_response = cls(
            check_id=check_id,
            check_type=check_type,
            deadline_at=deadline_at,
            queued=queued,
            requested_at=requested_at,
            run_id=run_id,
            status=status,
            locations=locations,
        )

        check_run_now_response.additional_properties = d
        return check_run_now_response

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
