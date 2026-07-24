from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.service_update_metadata_json_type_0 import (
        ServiceUpdateMetadataJsonType0,
    )


T = TypeVar("T", bound="ServiceUpdate")


@_attrs_define
class ServiceUpdate:
    """
    Attributes:
        name (None | str | Unset):
        description (None | str | Unset):
        repo_url (None | str | Unset):
        docs_url (None | str | Unset):
        owner_team_id (int | None | Unset):
        escalation_policy_id (int | None | Unset):
        slack_channel (None | str | Unset):
        notification_channel_ids (list[int] | None | Unset):
        tier (None | str | Unset):
        metadata_json (None | ServiceUpdateMetadataJsonType0 | Unset):
        is_active (bool | None | Unset):
    """

    name: None | str | Unset = UNSET
    description: None | str | Unset = UNSET
    repo_url: None | str | Unset = UNSET
    docs_url: None | str | Unset = UNSET
    owner_team_id: int | None | Unset = UNSET
    escalation_policy_id: int | None | Unset = UNSET
    slack_channel: None | str | Unset = UNSET
    notification_channel_ids: list[int] | None | Unset = UNSET
    tier: None | str | Unset = UNSET
    metadata_json: None | ServiceUpdateMetadataJsonType0 | Unset = UNSET
    is_active: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.service_update_metadata_json_type_0 import (
            ServiceUpdateMetadataJsonType0,
        )

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        repo_url: None | str | Unset
        if isinstance(self.repo_url, Unset):
            repo_url = UNSET
        else:
            repo_url = self.repo_url

        docs_url: None | str | Unset
        if isinstance(self.docs_url, Unset):
            docs_url = UNSET
        else:
            docs_url = self.docs_url

        owner_team_id: int | None | Unset
        if isinstance(self.owner_team_id, Unset):
            owner_team_id = UNSET
        else:
            owner_team_id = self.owner_team_id

        escalation_policy_id: int | None | Unset
        if isinstance(self.escalation_policy_id, Unset):
            escalation_policy_id = UNSET
        else:
            escalation_policy_id = self.escalation_policy_id

        slack_channel: None | str | Unset
        if isinstance(self.slack_channel, Unset):
            slack_channel = UNSET
        else:
            slack_channel = self.slack_channel

        notification_channel_ids: list[int] | None | Unset
        if isinstance(self.notification_channel_ids, Unset):
            notification_channel_ids = UNSET
        elif isinstance(self.notification_channel_ids, list):
            notification_channel_ids = self.notification_channel_ids

        else:
            notification_channel_ids = self.notification_channel_ids

        tier: None | str | Unset
        if isinstance(self.tier, Unset):
            tier = UNSET
        else:
            tier = self.tier

        metadata_json: dict[str, Any] | None | Unset
        if isinstance(self.metadata_json, Unset):
            metadata_json = UNSET
        elif isinstance(self.metadata_json, ServiceUpdateMetadataJsonType0):
            metadata_json = self.metadata_json.to_dict()
        else:
            metadata_json = self.metadata_json

        is_active: bool | None | Unset
        if isinstance(self.is_active, Unset):
            is_active = UNSET
        else:
            is_active = self.is_active

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if repo_url is not UNSET:
            field_dict["repo_url"] = repo_url
        if docs_url is not UNSET:
            field_dict["docs_url"] = docs_url
        if owner_team_id is not UNSET:
            field_dict["owner_team_id"] = owner_team_id
        if escalation_policy_id is not UNSET:
            field_dict["escalation_policy_id"] = escalation_policy_id
        if slack_channel is not UNSET:
            field_dict["slack_channel"] = slack_channel
        if notification_channel_ids is not UNSET:
            field_dict["notification_channel_ids"] = notification_channel_ids
        if tier is not UNSET:
            field_dict["tier"] = tier
        if metadata_json is not UNSET:
            field_dict["metadata_json"] = metadata_json
        if is_active is not UNSET:
            field_dict["is_active"] = is_active

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.service_update_metadata_json_type_0 import (
            ServiceUpdateMetadataJsonType0,
        )

        d = dict(src_dict)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_repo_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        repo_url = _parse_repo_url(d.pop("repo_url", UNSET))

        def _parse_docs_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        docs_url = _parse_docs_url(d.pop("docs_url", UNSET))

        def _parse_owner_team_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        owner_team_id = _parse_owner_team_id(d.pop("owner_team_id", UNSET))

        def _parse_escalation_policy_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        escalation_policy_id = _parse_escalation_policy_id(
            d.pop("escalation_policy_id", UNSET)
        )

        def _parse_slack_channel(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        slack_channel = _parse_slack_channel(d.pop("slack_channel", UNSET))

        def _parse_notification_channel_ids(data: object) -> list[int] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                notification_channel_ids_type_0 = cast(list[int], data)

                return notification_channel_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int] | None | Unset, data)

        notification_channel_ids = _parse_notification_channel_ids(
            d.pop("notification_channel_ids", UNSET)
        )

        def _parse_tier(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tier = _parse_tier(d.pop("tier", UNSET))

        def _parse_metadata_json(
            data: object,
        ) -> None | ServiceUpdateMetadataJsonType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                metadata_json_type_0 = ServiceUpdateMetadataJsonType0.from_dict(data)

                return metadata_json_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ServiceUpdateMetadataJsonType0 | Unset, data)

        metadata_json = _parse_metadata_json(d.pop("metadata_json", UNSET))

        def _parse_is_active(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_active = _parse_is_active(d.pop("is_active", UNSET))

        service_update = cls(
            name=name,
            description=description,
            repo_url=repo_url,
            docs_url=docs_url,
            owner_team_id=owner_team_id,
            escalation_policy_id=escalation_policy_id,
            slack_channel=slack_channel,
            notification_channel_ids=notification_channel_ids,
            tier=tier,
            metadata_json=metadata_json,
            is_active=is_active,
        )

        service_update.additional_properties = d
        return service_update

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
