from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="BotUaStateResponse")


@_attrs_define
class BotUaStateResponse:
    """
    Attributes:
        checked_at (str):
        state (str):
        bot_final_url (None | str | Unset):
        browser_final_url (None | str | Unset):
        confirmed_state (None | str | Unset):
        different_since (None | str | Unset):
        excerpt (None | str | Unset):
        inconclusive_since (None | str | Unset):
        location (None | str | Unset):
        reason (None | str | Unset):
    """

    checked_at: str
    state: str
    bot_final_url: None | str | Unset = UNSET
    browser_final_url: None | str | Unset = UNSET
    confirmed_state: None | str | Unset = UNSET
    different_since: None | str | Unset = UNSET
    excerpt: None | str | Unset = UNSET
    inconclusive_since: None | str | Unset = UNSET
    location: None | str | Unset = UNSET
    reason: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        checked_at = self.checked_at

        state = self.state

        bot_final_url: None | str | Unset
        if isinstance(self.bot_final_url, Unset):
            bot_final_url = UNSET
        else:
            bot_final_url = self.bot_final_url

        browser_final_url: None | str | Unset
        if isinstance(self.browser_final_url, Unset):
            browser_final_url = UNSET
        else:
            browser_final_url = self.browser_final_url

        confirmed_state: None | str | Unset
        if isinstance(self.confirmed_state, Unset):
            confirmed_state = UNSET
        else:
            confirmed_state = self.confirmed_state

        different_since: None | str | Unset
        if isinstance(self.different_since, Unset):
            different_since = UNSET
        else:
            different_since = self.different_since

        excerpt: None | str | Unset
        if isinstance(self.excerpt, Unset):
            excerpt = UNSET
        else:
            excerpt = self.excerpt

        inconclusive_since: None | str | Unset
        if isinstance(self.inconclusive_since, Unset):
            inconclusive_since = UNSET
        else:
            inconclusive_since = self.inconclusive_since

        location: None | str | Unset
        if isinstance(self.location, Unset):
            location = UNSET
        else:
            location = self.location

        reason: None | str | Unset
        if isinstance(self.reason, Unset):
            reason = UNSET
        else:
            reason = self.reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "checked_at": checked_at,
                "state": state,
            }
        )
        if bot_final_url is not UNSET:
            field_dict["bot_final_url"] = bot_final_url
        if browser_final_url is not UNSET:
            field_dict["browser_final_url"] = browser_final_url
        if confirmed_state is not UNSET:
            field_dict["confirmed_state"] = confirmed_state
        if different_since is not UNSET:
            field_dict["different_since"] = different_since
        if excerpt is not UNSET:
            field_dict["excerpt"] = excerpt
        if inconclusive_since is not UNSET:
            field_dict["inconclusive_since"] = inconclusive_since
        if location is not UNSET:
            field_dict["location"] = location
        if reason is not UNSET:
            field_dict["reason"] = reason

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        checked_at = d.pop("checked_at")

        state = d.pop("state")

        def _parse_bot_final_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bot_final_url = _parse_bot_final_url(d.pop("bot_final_url", UNSET))

        def _parse_browser_final_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        browser_final_url = _parse_browser_final_url(d.pop("browser_final_url", UNSET))

        def _parse_confirmed_state(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        confirmed_state = _parse_confirmed_state(d.pop("confirmed_state", UNSET))

        def _parse_different_since(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        different_since = _parse_different_since(d.pop("different_since", UNSET))

        def _parse_excerpt(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        excerpt = _parse_excerpt(d.pop("excerpt", UNSET))

        def _parse_inconclusive_since(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        inconclusive_since = _parse_inconclusive_since(
            d.pop("inconclusive_since", UNSET)
        )

        def _parse_location(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        location = _parse_location(d.pop("location", UNSET))

        def _parse_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reason = _parse_reason(d.pop("reason", UNSET))

        bot_ua_state_response = cls(
            checked_at=checked_at,
            state=state,
            bot_final_url=bot_final_url,
            browser_final_url=browser_final_url,
            confirmed_state=confirmed_state,
            different_since=different_since,
            excerpt=excerpt,
            inconclusive_since=inconclusive_since,
            location=location,
            reason=reason,
        )

        bot_ua_state_response.additional_properties = d
        return bot_ua_state_response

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
