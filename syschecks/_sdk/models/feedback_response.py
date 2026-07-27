from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="FeedbackResponse")


@_attrs_define
class FeedbackResponse:
    """
    Attributes:
        id (int):
        user_id (int):
        organization_id (int | None):
        title (str):
        description (str):
        category (str):
        status (str):
        priority (str):
        admin_notes (None | str):
        page_url (None | str):
        user_agent (None | str):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        resolved_at (datetime.datetime | None):
        user_email (None | str | Unset):
        screenshot_filename (None | str | Unset):
        deck_card_url (None | str | Unset):
    """

    id: int
    user_id: int
    organization_id: int | None
    title: str
    description: str
    category: str
    status: str
    priority: str
    admin_notes: None | str
    page_url: None | str
    user_agent: None | str
    created_at: datetime.datetime
    updated_at: datetime.datetime
    resolved_at: datetime.datetime | None
    user_email: None | str | Unset = UNSET
    screenshot_filename: None | str | Unset = UNSET
    deck_card_url: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        user_id = self.user_id

        organization_id: int | None
        organization_id = self.organization_id

        title = self.title

        description = self.description

        category = self.category

        status = self.status

        priority = self.priority

        admin_notes: None | str
        admin_notes = self.admin_notes

        page_url: None | str
        page_url = self.page_url

        user_agent: None | str
        user_agent = self.user_agent

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        resolved_at: None | str
        if isinstance(self.resolved_at, datetime.datetime):
            resolved_at = self.resolved_at.isoformat()
        else:
            resolved_at = self.resolved_at

        user_email: None | str | Unset
        if isinstance(self.user_email, Unset):
            user_email = UNSET
        else:
            user_email = self.user_email

        screenshot_filename: None | str | Unset
        if isinstance(self.screenshot_filename, Unset):
            screenshot_filename = UNSET
        else:
            screenshot_filename = self.screenshot_filename

        deck_card_url: None | str | Unset
        if isinstance(self.deck_card_url, Unset):
            deck_card_url = UNSET
        else:
            deck_card_url = self.deck_card_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "user_id": user_id,
                "organization_id": organization_id,
                "title": title,
                "description": description,
                "category": category,
                "status": status,
                "priority": priority,
                "admin_notes": admin_notes,
                "page_url": page_url,
                "user_agent": user_agent,
                "created_at": created_at,
                "updated_at": updated_at,
                "resolved_at": resolved_at,
            }
        )
        if user_email is not UNSET:
            field_dict["user_email"] = user_email
        if screenshot_filename is not UNSET:
            field_dict["screenshot_filename"] = screenshot_filename
        if deck_card_url is not UNSET:
            field_dict["deck_card_url"] = deck_card_url

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        user_id = d.pop("user_id")

        def _parse_organization_id(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        organization_id = _parse_organization_id(d.pop("organization_id"))

        title = d.pop("title")

        description = d.pop("description")

        category = d.pop("category")

        status = d.pop("status")

        priority = d.pop("priority")

        def _parse_admin_notes(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        admin_notes = _parse_admin_notes(d.pop("admin_notes"))

        def _parse_page_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        page_url = _parse_page_url(d.pop("page_url"))

        def _parse_user_agent(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        user_agent = _parse_user_agent(d.pop("user_agent"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        def _parse_resolved_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                resolved_at_type_0 = datetime.datetime.fromisoformat(data)

                return resolved_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        resolved_at = _parse_resolved_at(d.pop("resolved_at"))

        def _parse_user_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        user_email = _parse_user_email(d.pop("user_email", UNSET))

        def _parse_screenshot_filename(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        screenshot_filename = _parse_screenshot_filename(
            d.pop("screenshot_filename", UNSET)
        )

        def _parse_deck_card_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        deck_card_url = _parse_deck_card_url(d.pop("deck_card_url", UNSET))

        feedback_response = cls(
            id=id,
            user_id=user_id,
            organization_id=organization_id,
            title=title,
            description=description,
            category=category,
            status=status,
            priority=priority,
            admin_notes=admin_notes,
            page_url=page_url,
            user_agent=user_agent,
            created_at=created_at,
            updated_at=updated_at,
            resolved_at=resolved_at,
            user_email=user_email,
            screenshot_filename=screenshot_filename,
            deck_card_url=deck_card_url,
        )

        feedback_response.additional_properties = d
        return feedback_response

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
