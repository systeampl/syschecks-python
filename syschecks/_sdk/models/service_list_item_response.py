from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.service_list_item_response_metadata_json_type_0 import (
        ServiceListItemResponseMetadataJsonType0,
    )
    from ..models.service_notification_channel_brief import (
        ServiceNotificationChannelBrief,
    )


T = TypeVar("T", bound="ServiceListItemResponse")


@_attrs_define
class ServiceListItemResponse:
    """
    Attributes:
        id (int):
        organization_id (int):
        name (str):
        slug (str):
        tier (str):
        is_active (bool):
        checks_count (int):
        health_status (str):
        down_checks (int):
        degraded_checks (int):
        description (None | str | Unset):
        repo_url (None | str | Unset):
        docs_url (None | str | Unset):
        owner_team_id (int | None | Unset):
        owner_team_name (None | str | Unset):
        escalation_policy_id (int | None | Unset):
        escalation_policy_name (None | str | Unset):
        slack_channel (None | str | Unset):
        notification_channels (list[ServiceNotificationChannelBrief] | Unset):
        metadata_json (None | ServiceListItemResponseMetadataJsonType0 | Unset):
        created_at (None | str | Unset):
        updated_at (None | str | Unset):
    """

    id: int
    organization_id: int
    name: str
    slug: str
    tier: str
    is_active: bool
    checks_count: int
    health_status: str
    down_checks: int
    degraded_checks: int
    description: None | str | Unset = UNSET
    repo_url: None | str | Unset = UNSET
    docs_url: None | str | Unset = UNSET
    owner_team_id: int | None | Unset = UNSET
    owner_team_name: None | str | Unset = UNSET
    escalation_policy_id: int | None | Unset = UNSET
    escalation_policy_name: None | str | Unset = UNSET
    slack_channel: None | str | Unset = UNSET
    notification_channels: list[ServiceNotificationChannelBrief] | Unset = UNSET
    metadata_json: None | ServiceListItemResponseMetadataJsonType0 | Unset = UNSET
    created_at: None | str | Unset = UNSET
    updated_at: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.service_list_item_response_metadata_json_type_0 import (
            ServiceListItemResponseMetadataJsonType0,
        )

        id = self.id

        organization_id = self.organization_id

        name = self.name

        slug = self.slug

        tier = self.tier

        is_active = self.is_active

        checks_count = self.checks_count

        health_status = self.health_status

        down_checks = self.down_checks

        degraded_checks = self.degraded_checks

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

        owner_team_name: None | str | Unset
        if isinstance(self.owner_team_name, Unset):
            owner_team_name = UNSET
        else:
            owner_team_name = self.owner_team_name

        escalation_policy_id: int | None | Unset
        if isinstance(self.escalation_policy_id, Unset):
            escalation_policy_id = UNSET
        else:
            escalation_policy_id = self.escalation_policy_id

        escalation_policy_name: None | str | Unset
        if isinstance(self.escalation_policy_name, Unset):
            escalation_policy_name = UNSET
        else:
            escalation_policy_name = self.escalation_policy_name

        slack_channel: None | str | Unset
        if isinstance(self.slack_channel, Unset):
            slack_channel = UNSET
        else:
            slack_channel = self.slack_channel

        notification_channels: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.notification_channels, Unset):
            notification_channels = []
            for notification_channels_item_data in self.notification_channels:
                notification_channels_item = notification_channels_item_data.to_dict()
                notification_channels.append(notification_channels_item)

        metadata_json: dict[str, Any] | None | Unset
        if isinstance(self.metadata_json, Unset):
            metadata_json = UNSET
        elif isinstance(self.metadata_json, ServiceListItemResponseMetadataJsonType0):
            metadata_json = self.metadata_json.to_dict()
        else:
            metadata_json = self.metadata_json

        created_at: None | str | Unset
        if isinstance(self.created_at, Unset):
            created_at = UNSET
        else:
            created_at = self.created_at

        updated_at: None | str | Unset
        if isinstance(self.updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = self.updated_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "organization_id": organization_id,
                "name": name,
                "slug": slug,
                "tier": tier,
                "is_active": is_active,
                "checks_count": checks_count,
                "health_status": health_status,
                "down_checks": down_checks,
                "degraded_checks": degraded_checks,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if repo_url is not UNSET:
            field_dict["repo_url"] = repo_url
        if docs_url is not UNSET:
            field_dict["docs_url"] = docs_url
        if owner_team_id is not UNSET:
            field_dict["owner_team_id"] = owner_team_id
        if owner_team_name is not UNSET:
            field_dict["owner_team_name"] = owner_team_name
        if escalation_policy_id is not UNSET:
            field_dict["escalation_policy_id"] = escalation_policy_id
        if escalation_policy_name is not UNSET:
            field_dict["escalation_policy_name"] = escalation_policy_name
        if slack_channel is not UNSET:
            field_dict["slack_channel"] = slack_channel
        if notification_channels is not UNSET:
            field_dict["notification_channels"] = notification_channels
        if metadata_json is not UNSET:
            field_dict["metadata_json"] = metadata_json
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.service_list_item_response_metadata_json_type_0 import (
            ServiceListItemResponseMetadataJsonType0,
        )
        from ..models.service_notification_channel_brief import (
            ServiceNotificationChannelBrief,
        )

        d = dict(src_dict)
        id = d.pop("id")

        organization_id = d.pop("organization_id")

        name = d.pop("name")

        slug = d.pop("slug")

        tier = d.pop("tier")

        is_active = d.pop("is_active")

        checks_count = d.pop("checks_count")

        health_status = d.pop("health_status")

        down_checks = d.pop("down_checks")

        degraded_checks = d.pop("degraded_checks")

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

        def _parse_owner_team_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        owner_team_name = _parse_owner_team_name(d.pop("owner_team_name", UNSET))

        def _parse_escalation_policy_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        escalation_policy_id = _parse_escalation_policy_id(
            d.pop("escalation_policy_id", UNSET)
        )

        def _parse_escalation_policy_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        escalation_policy_name = _parse_escalation_policy_name(
            d.pop("escalation_policy_name", UNSET)
        )

        def _parse_slack_channel(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        slack_channel = _parse_slack_channel(d.pop("slack_channel", UNSET))

        _notification_channels = d.pop("notification_channels", UNSET)
        notification_channels: list[ServiceNotificationChannelBrief] | Unset = UNSET
        if _notification_channels is not UNSET:
            notification_channels = []
            for notification_channels_item_data in _notification_channels:
                notification_channels_item = ServiceNotificationChannelBrief.from_dict(
                    notification_channels_item_data
                )

                notification_channels.append(notification_channels_item)

        def _parse_metadata_json(
            data: object,
        ) -> None | ServiceListItemResponseMetadataJsonType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                metadata_json_type_0 = (
                    ServiceListItemResponseMetadataJsonType0.from_dict(data)
                )

                return metadata_json_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ServiceListItemResponseMetadataJsonType0 | Unset, data)

        metadata_json = _parse_metadata_json(d.pop("metadata_json", UNSET))

        def _parse_created_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        created_at = _parse_created_at(d.pop("created_at", UNSET))

        def _parse_updated_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        updated_at = _parse_updated_at(d.pop("updated_at", UNSET))

        service_list_item_response = cls(
            id=id,
            organization_id=organization_id,
            name=name,
            slug=slug,
            tier=tier,
            is_active=is_active,
            checks_count=checks_count,
            health_status=health_status,
            down_checks=down_checks,
            degraded_checks=degraded_checks,
            description=description,
            repo_url=repo_url,
            docs_url=docs_url,
            owner_team_id=owner_team_id,
            owner_team_name=owner_team_name,
            escalation_policy_id=escalation_policy_id,
            escalation_policy_name=escalation_policy_name,
            slack_channel=slack_channel,
            notification_channels=notification_channels,
            metadata_json=metadata_json,
            created_at=created_at,
            updated_at=updated_at,
        )

        service_list_item_response.additional_properties = d
        return service_list_item_response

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
