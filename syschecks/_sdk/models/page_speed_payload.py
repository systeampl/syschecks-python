from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.page_speed_payload_breakdown_type_0 import (
        PageSpeedPayloadBreakdownType0,
    )
    from ..models.page_speed_payload_rules_item import PageSpeedPayloadRulesItem
    from ..models.page_speed_payload_waterfall_item import PageSpeedPayloadWaterfallItem


T = TypeVar("T", bound="PageSpeedPayload")


@_attrs_define
class PageSpeedPayload:
    """One page-speed measurement, as produced by the Go checker.

    Every field is optional: a timed-out or failed run still submits whatever it managed to
    measure, and rejecting a partial run would throw away exactly the data a customer needs
    to explain why their page is slow.

        Attributes:
            load_time_ms (int | None | Unset):
            ttfb_ms (int | None | Unset):
            total_size_bytes (int | None | Unset):
            request_count (int | None | Unset):
            score (int | None | Unset):
            grade (None | str | Unset):
            breakdown (None | PageSpeedPayloadBreakdownType0 | Unset):
            rules (list[PageSpeedPayloadRulesItem] | Unset):
            waterfall (list[PageSpeedPayloadWaterfallItem] | Unset):
            waterfall_truncated (bool | Unset):  Default: False.
            timed_out (bool | Unset):  Default: False.
            error (None | str | Unset):
    """

    load_time_ms: int | None | Unset = UNSET
    ttfb_ms: int | None | Unset = UNSET
    total_size_bytes: int | None | Unset = UNSET
    request_count: int | None | Unset = UNSET
    score: int | None | Unset = UNSET
    grade: None | str | Unset = UNSET
    breakdown: None | PageSpeedPayloadBreakdownType0 | Unset = UNSET
    rules: list[PageSpeedPayloadRulesItem] | Unset = UNSET
    waterfall: list[PageSpeedPayloadWaterfallItem] | Unset = UNSET
    waterfall_truncated: bool | Unset = False
    timed_out: bool | Unset = False
    error: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.page_speed_payload_breakdown_type_0 import (
            PageSpeedPayloadBreakdownType0,
        )

        load_time_ms: int | None | Unset
        if isinstance(self.load_time_ms, Unset):
            load_time_ms = UNSET
        else:
            load_time_ms = self.load_time_ms

        ttfb_ms: int | None | Unset
        if isinstance(self.ttfb_ms, Unset):
            ttfb_ms = UNSET
        else:
            ttfb_ms = self.ttfb_ms

        total_size_bytes: int | None | Unset
        if isinstance(self.total_size_bytes, Unset):
            total_size_bytes = UNSET
        else:
            total_size_bytes = self.total_size_bytes

        request_count: int | None | Unset
        if isinstance(self.request_count, Unset):
            request_count = UNSET
        else:
            request_count = self.request_count

        score: int | None | Unset
        if isinstance(self.score, Unset):
            score = UNSET
        else:
            score = self.score

        grade: None | str | Unset
        if isinstance(self.grade, Unset):
            grade = UNSET
        else:
            grade = self.grade

        breakdown: dict[str, Any] | None | Unset
        if isinstance(self.breakdown, Unset):
            breakdown = UNSET
        elif isinstance(self.breakdown, PageSpeedPayloadBreakdownType0):
            breakdown = self.breakdown.to_dict()
        else:
            breakdown = self.breakdown

        rules: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.rules, Unset):
            rules = []
            for rules_item_data in self.rules:
                rules_item = rules_item_data.to_dict()
                rules.append(rules_item)

        waterfall: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.waterfall, Unset):
            waterfall = []
            for waterfall_item_data in self.waterfall:
                waterfall_item = waterfall_item_data.to_dict()
                waterfall.append(waterfall_item)

        waterfall_truncated = self.waterfall_truncated

        timed_out = self.timed_out

        error: None | str | Unset
        if isinstance(self.error, Unset):
            error = UNSET
        else:
            error = self.error

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if load_time_ms is not UNSET:
            field_dict["load_time_ms"] = load_time_ms
        if ttfb_ms is not UNSET:
            field_dict["ttfb_ms"] = ttfb_ms
        if total_size_bytes is not UNSET:
            field_dict["total_size_bytes"] = total_size_bytes
        if request_count is not UNSET:
            field_dict["request_count"] = request_count
        if score is not UNSET:
            field_dict["score"] = score
        if grade is not UNSET:
            field_dict["grade"] = grade
        if breakdown is not UNSET:
            field_dict["breakdown"] = breakdown
        if rules is not UNSET:
            field_dict["rules"] = rules
        if waterfall is not UNSET:
            field_dict["waterfall"] = waterfall
        if waterfall_truncated is not UNSET:
            field_dict["waterfall_truncated"] = waterfall_truncated
        if timed_out is not UNSET:
            field_dict["timed_out"] = timed_out
        if error is not UNSET:
            field_dict["error"] = error

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.page_speed_payload_breakdown_type_0 import (
            PageSpeedPayloadBreakdownType0,
        )
        from ..models.page_speed_payload_rules_item import PageSpeedPayloadRulesItem
        from ..models.page_speed_payload_waterfall_item import (
            PageSpeedPayloadWaterfallItem,
        )

        d = dict(src_dict)

        def _parse_load_time_ms(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        load_time_ms = _parse_load_time_ms(d.pop("load_time_ms", UNSET))

        def _parse_ttfb_ms(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        ttfb_ms = _parse_ttfb_ms(d.pop("ttfb_ms", UNSET))

        def _parse_total_size_bytes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        total_size_bytes = _parse_total_size_bytes(d.pop("total_size_bytes", UNSET))

        def _parse_request_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        request_count = _parse_request_count(d.pop("request_count", UNSET))

        def _parse_score(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        score = _parse_score(d.pop("score", UNSET))

        def _parse_grade(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        grade = _parse_grade(d.pop("grade", UNSET))

        def _parse_breakdown(
            data: object,
        ) -> None | PageSpeedPayloadBreakdownType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                breakdown_type_0 = PageSpeedPayloadBreakdownType0.from_dict(data)

                return breakdown_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PageSpeedPayloadBreakdownType0 | Unset, data)

        breakdown = _parse_breakdown(d.pop("breakdown", UNSET))

        _rules = d.pop("rules", UNSET)
        rules: list[PageSpeedPayloadRulesItem] | Unset = UNSET
        if _rules is not UNSET:
            rules = []
            for rules_item_data in _rules:
                rules_item = PageSpeedPayloadRulesItem.from_dict(rules_item_data)

                rules.append(rules_item)

        _waterfall = d.pop("waterfall", UNSET)
        waterfall: list[PageSpeedPayloadWaterfallItem] | Unset = UNSET
        if _waterfall is not UNSET:
            waterfall = []
            for waterfall_item_data in _waterfall:
                waterfall_item = PageSpeedPayloadWaterfallItem.from_dict(
                    waterfall_item_data
                )

                waterfall.append(waterfall_item)

        waterfall_truncated = d.pop("waterfall_truncated", UNSET)

        timed_out = d.pop("timed_out", UNSET)

        def _parse_error(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        error = _parse_error(d.pop("error", UNSET))

        page_speed_payload = cls(
            load_time_ms=load_time_ms,
            ttfb_ms=ttfb_ms,
            total_size_bytes=total_size_bytes,
            request_count=request_count,
            score=score,
            grade=grade,
            breakdown=breakdown,
            rules=rules,
            waterfall=waterfall,
            waterfall_truncated=waterfall_truncated,
            timed_out=timed_out,
            error=error,
        )

        page_speed_payload.additional_properties = d
        return page_speed_payload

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
