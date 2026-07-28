from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.page_speed_payload import PageSpeedPayload


T = TypeVar("T", bound="PageSpeedResultRequest")


@_attrs_define
class PageSpeedResultRequest:
    """The body of POST /api/agents/pagespeed-results — ONE run, for ONE check.

    `executed_at` arrives tz-AWARE (the agent stamps local time.Now(), so the JSON carries an
    RFC3339 offset). It is converted with to_naive_utc() at the boundary, never persisted as-is.

        Attributes:
            check_id (int):
            pagespeed (PageSpeedPayload): One page-speed measurement, as produced by the Go checker.

                Every field is optional: a timed-out or failed run still submits whatever it managed to
                measure, and rejecting a partial run would throw away exactly the data a customer needs
                to explain why their page is slow.
            executed_at (None | str | Unset):
    """

    check_id: int
    pagespeed: PageSpeedPayload
    executed_at: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        check_id = self.check_id

        pagespeed = self.pagespeed.to_dict()

        executed_at: None | str | Unset
        if isinstance(self.executed_at, Unset):
            executed_at = UNSET
        else:
            executed_at = self.executed_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "check_id": check_id,
                "pagespeed": pagespeed,
            }
        )
        if executed_at is not UNSET:
            field_dict["executed_at"] = executed_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.page_speed_payload import PageSpeedPayload

        d = dict(src_dict)
        check_id = d.pop("check_id")

        pagespeed = PageSpeedPayload.from_dict(d.pop("pagespeed"))

        def _parse_executed_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        executed_at = _parse_executed_at(d.pop("executed_at", UNSET))

        page_speed_result_request = cls(
            check_id=check_id,
            pagespeed=pagespeed,
            executed_at=executed_at,
        )

        page_speed_result_request.additional_properties = d
        return page_speed_result_request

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
