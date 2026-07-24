from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="BodySubmitFeedbackApiFeedbackPost")


@_attrs_define
class BodySubmitFeedbackApiFeedbackPost:
    """
    Attributes:
        title (str):
        description (str):
        category (str | Unset):  Default: 'FEEDBACK'.
        page_url (str | Unset):
        user_agent (str | Unset):
        screenshot (str | Unset):
    """

    title: str
    description: str
    category: str | Unset = "FEEDBACK"
    page_url: str | Unset = UNSET
    user_agent: str | Unset = UNSET
    screenshot: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        title = self.title

        description = self.description

        category = self.category

        page_url = self.page_url

        user_agent = self.user_agent

        screenshot = self.screenshot

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "title": title,
                "description": description,
            }
        )
        if category is not UNSET:
            field_dict["category"] = category
        if page_url is not UNSET:
            field_dict["page_url"] = page_url
        if user_agent is not UNSET:
            field_dict["user_agent"] = user_agent
        if screenshot is not UNSET:
            field_dict["screenshot"] = screenshot

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        title = d.pop("title")

        description = d.pop("description")

        category = d.pop("category", UNSET)

        page_url = d.pop("page_url", UNSET)

        user_agent = d.pop("user_agent", UNSET)

        screenshot = d.pop("screenshot", UNSET)

        body_submit_feedback_api_feedback_post = cls(
            title=title,
            description=description,
            category=category,
            page_url=page_url,
            user_agent=user_agent,
            screenshot=screenshot,
        )

        body_submit_feedback_api_feedback_post.additional_properties = d
        return body_submit_feedback_api_feedback_post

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
