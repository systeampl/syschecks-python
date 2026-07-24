from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse
from typing_extensions import Self

from ..models.check_status import CheckStatus
from ..models.ping_type import PingType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.check_log_response_trace_data_type_0 import (
        CheckLogResponseTraceDataType0,
    )


T = TypeVar("T", bound="CheckLogResponse")


@_attrs_define
class CheckLogResponse:
    """
    Attributes:
        id (int):
        check_id (int):
        status_old (CheckStatus):
        status_new (CheckStatus):
        timestamp (datetime.datetime):
        note (None | str | Unset):
        response_time (int | None | Unset):
        trace_data (CheckLogResponseTraceDataType0 | None | Unset):
        ping_type (None | PingType | Unset):
        ping_body (None | str | Unset):
        exit_code (int | None | Unset):
        duration (int | None | Unset):
        run_id (None | str | Unset):
    """

    id: int
    check_id: int
    status_old: CheckStatus
    status_new: CheckStatus
    timestamp: datetime.datetime
    note: None | str | Unset = UNSET
    response_time: int | None | Unset = UNSET
    trace_data: CheckLogResponseTraceDataType0 | None | Unset = UNSET
    ping_type: None | PingType | Unset = UNSET
    ping_body: None | str | Unset = UNSET
    exit_code: int | None | Unset = UNSET
    duration: int | None | Unset = UNSET
    run_id: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.check_log_response_trace_data_type_0 import (
            CheckLogResponseTraceDataType0,
        )

        id = self.id

        check_id = self.check_id

        status_old = self.status_old.value

        status_new = self.status_new.value

        timestamp = self.timestamp.isoformat()

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note

        response_time: int | None | Unset
        if isinstance(self.response_time, Unset):
            response_time = UNSET
        else:
            response_time = self.response_time

        trace_data: dict[str, Any] | None | Unset
        if isinstance(self.trace_data, Unset):
            trace_data = UNSET
        elif isinstance(self.trace_data, CheckLogResponseTraceDataType0):
            trace_data = self.trace_data.to_dict()
        else:
            trace_data = self.trace_data

        ping_type: None | str | Unset
        if isinstance(self.ping_type, Unset):
            ping_type = UNSET
        elif isinstance(self.ping_type, PingType):
            ping_type = self.ping_type.value
        else:
            ping_type = self.ping_type

        ping_body: None | str | Unset
        if isinstance(self.ping_body, Unset):
            ping_body = UNSET
        else:
            ping_body = self.ping_body

        exit_code: int | None | Unset
        if isinstance(self.exit_code, Unset):
            exit_code = UNSET
        else:
            exit_code = self.exit_code

        duration: int | None | Unset
        if isinstance(self.duration, Unset):
            duration = UNSET
        else:
            duration = self.duration

        run_id: None | str | Unset
        if isinstance(self.run_id, Unset):
            run_id = UNSET
        else:
            run_id = self.run_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "check_id": check_id,
                "status_old": status_old,
                "status_new": status_new,
                "timestamp": timestamp,
            }
        )
        if note is not UNSET:
            field_dict["note"] = note
        if response_time is not UNSET:
            field_dict["response_time"] = response_time
        if trace_data is not UNSET:
            field_dict["trace_data"] = trace_data
        if ping_type is not UNSET:
            field_dict["ping_type"] = ping_type
        if ping_body is not UNSET:
            field_dict["ping_body"] = ping_body
        if exit_code is not UNSET:
            field_dict["exit_code"] = exit_code
        if duration is not UNSET:
            field_dict["duration"] = duration
        if run_id is not UNSET:
            field_dict["run_id"] = run_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.check_log_response_trace_data_type_0 import (
            CheckLogResponseTraceDataType0,
        )

        d = dict(src_dict)
        id = d.pop("id")

        check_id = d.pop("check_id")

        status_old = CheckStatus(d.pop("status_old"))

        status_new = CheckStatus(d.pop("status_new"))

        timestamp = isoparse(d.pop("timestamp"))

        def _parse_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        note = _parse_note(d.pop("note", UNSET))

        def _parse_response_time(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        response_time = _parse_response_time(d.pop("response_time", UNSET))

        def _parse_trace_data(
            data: object,
        ) -> CheckLogResponseTraceDataType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                trace_data_type_0 = CheckLogResponseTraceDataType0.from_dict(data)

                return trace_data_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CheckLogResponseTraceDataType0 | None | Unset, data)

        trace_data = _parse_trace_data(d.pop("trace_data", UNSET))

        def _parse_ping_type(data: object) -> None | PingType | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                ping_type_type_0 = PingType(data)

                return ping_type_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PingType | Unset, data)

        ping_type = _parse_ping_type(d.pop("ping_type", UNSET))

        def _parse_ping_body(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ping_body = _parse_ping_body(d.pop("ping_body", UNSET))

        def _parse_exit_code(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        exit_code = _parse_exit_code(d.pop("exit_code", UNSET))

        def _parse_duration(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        duration = _parse_duration(d.pop("duration", UNSET))

        def _parse_run_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        run_id = _parse_run_id(d.pop("run_id", UNSET))

        check_log_response = cls(
            id=id,
            check_id=check_id,
            status_old=status_old,
            status_new=status_new,
            timestamp=timestamp,
            note=note,
            response_time=response_time,
            trace_data=trace_data,
            ping_type=ping_type,
            ping_body=ping_body,
            exit_code=exit_code,
            duration=duration,
            run_id=run_id,
        )

        check_log_response.additional_properties = d
        return check_log_response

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
