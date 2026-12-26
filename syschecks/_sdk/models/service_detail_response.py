from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.service_check_ref import ServiceCheckRef
    from ..models.service_dependency_ref import ServiceDependencyRef
    from ..models.service_detail_response_metadata_json_type_0 import (
        ServiceDetailResponseMetadataJsonType0,
    )
    from ..models.service_notification_channel_brief import (
        ServiceNotificationChannelBrief,
    )


T = TypeVar("T", bound="ServiceDetailResponse")


@_attrs_define
class ServiceDetailResponse:
    """
    Attributes:
        checks_count (int):
        id (int):
        is_active (bool):
        name (str):
        organization_id (int):
        slug (str):
        tier (str):
        checks (list[ServiceCheckRef] | Unset):
        created_at (None | str | Unset):
        dependencies (list[ServiceDependencyRef] | Unset):
        dependents (list[ServiceDependencyRef] | Unset):
        description (None | str | Unset):
        docs_url (None | str | Unset):
        escalation_policy_id (int | None | Unset):
        escalation_policy_name (None | str | Unset):
        metadata_json (None | ServiceDetailResponseMetadataJsonType0 | Unset):
        notification_channels (list[ServiceNotificationChannelBrief] | Unset):
        owner_team_id (int | None | Unset):
        owner_team_name (None | str | Unset):
        repo_url (None | str | Unset):
        slack_channel (None | str | Unset):
        updated_at (None | str | Unset):
    """

    checks_count: int
    id: int
    is_active: bool
    name: str
    organization_id: int
    slug: str
    tier: str
    checks: list[ServiceCheckRef] | Unset = UNSET
    created_at: None | str | Unset = UNSET
    dependencies: list[ServiceDependencyRef] | Unset = UNSET
    dependents: list[ServiceDependencyRef] | Unset = UNSET
    description: None | str | Unset = UNSET
    docs_url: None | str | Unset = UNSET
    escalation_policy_id: int | None | Unset = UNSET
    escalation_policy_name: None | str | Unset = UNSET
    metadata_json: None | ServiceDetailResponseMetadataJsonType0 | Unset = UNSET
    notification_channels: list[ServiceNotificationChannelBrief] | Unset = UNSET
    owner_team_id: int | None | Unset = UNSET
    owner_team_name: None | str | Unset = UNSET
    repo_url: None | str | Unset = UNSET
    slack_channel: None | str | Unset = UNSET
    updated_at: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.service_detail_response_metadata_json_type_0 import (
            ServiceDetailResponseMetadataJsonType0,
        )

        checks_count = self.checks_count

        id = self.id

        is_active = self.is_active

        name = self.name

        organization_id = self.organization_id

        slug = self.slug

        tier = self.tier

        checks: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.checks, Unset):
            checks = []
            for checks_item_data in self.checks:
                checks_item = checks_item_data.to_dict()
                checks.append(checks_item)

        created_at: None | str | Unset
        if isinstance(self.created_at, Unset):
            created_at = UNSET
        else:
            created_at = self.created_at

        dependencies: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.dependencies, Unset):
            dependencies = []
            for dependencies_item_data in self.dependencies:
                dependencies_item = dependencies_item_data.to_dict()
                dependencies.append(dependencies_item)

        dependents: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.dependents, Unset):
            dependents = []
            for dependents_item_data in self.dependents:
                dependents_item = dependents_item_data.to_dict()
                dependents.append(dependents_item)

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        docs_url: None | str | Unset
        if isinstance(self.docs_url, Unset):
            docs_url = UNSET
        else:
            docs_url = self.docs_url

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

        metadata_json: dict[str, Any] | None | Unset
        if isinstance(self.metadata_json, Unset):
            metadata_json = UNSET
        elif isinstance(self.metadata_json, ServiceDetailResponseMetadataJsonType0):
            metadata_json = self.metadata_json.to_dict()
        else:
            metadata_json = self.metadata_json

        notification_channels: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.notification_channels, Unset):
            notification_channels = []
            for notification_channels_item_data in self.notification_channels:
                notification_channels_item = notification_channels_item_data.to_dict()
                notification_channels.append(notification_channels_item)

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

        repo_url: None | str | Unset
        if isinstance(self.repo_url, Unset):
            repo_url = UNSET
        else:
            repo_url = self.repo_url

        slack_channel: None | str | Unset
        if isinstance(self.slack_channel, Unset):
            slack_channel = UNSET
        else:
            slack_channel = self.slack_channel

        updated_at: None | str | Unset
        if isinstance(self.updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = self.updated_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "checks_count": checks_count,
                "id": id,
                "is_active": is_active,
                "name": name,
                "organization_id": organization_id,
                "slug": slug,
                "tier": tier,
            }
        )
        if checks is not UNSET:
            field_dict["checks"] = checks
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if dependencies is not UNSET:
            field_dict["dependencies"] = dependencies
        if dependents is not UNSET:
            field_dict["dependents"] = dependents
        if description is not UNSET:
            field_dict["description"] = description
        if docs_url is not UNSET:
            field_dict["docs_url"] = docs_url
        if escalation_policy_id is not UNSET:
            field_dict["escalation_policy_id"] = escalation_policy_id
        if escalation_policy_name is not UNSET:
            field_dict["escalation_policy_name"] = escalation_policy_name
        if metadata_json is not UNSET:
            field_dict["metadata_json"] = metadata_json
        if notification_channels is not UNSET:
            field_dict["notification_channels"] = notification_channels
        if owner_team_id is not UNSET:
            field_dict["owner_team_id"] = owner_team_id
        if owner_team_name is not UNSET:
            field_dict["owner_team_name"] = owner_team_name
        if repo_url is not UNSET:
            field_dict["repo_url"] = repo_url
        if slack_channel is not UNSET:
            field_dict["slack_channel"] = slack_channel
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.service_check_ref import ServiceCheckRef
        from ..models.service_dependency_ref import ServiceDependencyRef
        from ..models.service_detail_response_metadata_json_type_0 import (
            ServiceDetailResponseMetadataJsonType0,
        )
        from ..models.service_notification_channel_brief import (
            ServiceNotificationChannelBrief,
        )

        d = dict(src_dict)
        checks_count = d.pop("checks_count")

        id = d.pop("id")

        is_active = d.pop("is_active")

        name = d.pop("name")

        organization_id = d.pop("organization_id")

        slug = d.pop("slug")

        tier = d.pop("tier")

        _checks = d.pop("checks", UNSET)
        checks: list[ServiceCheckRef] | Unset = UNSET
        if _checks is not UNSET:
            checks = []
            for checks_item_data in _checks:
                checks_item = ServiceCheckRef.from_dict(checks_item_data)

                checks.append(checks_item)

        def _parse_created_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        created_at = _parse_created_at(d.pop("created_at", UNSET))

        _dependencies = d.pop("dependencies", UNSET)
        dependencies: list[ServiceDependencyRef] | Unset = UNSET
        if _dependencies is not UNSET:
            dependencies = []
            for dependencies_item_data in _dependencies:
                dependencies_item = ServiceDependencyRef.from_dict(
                    dependencies_item_data
                )

                dependencies.append(dependencies_item)

        _dependents = d.pop("dependents", UNSET)
        dependents: list[ServiceDependencyRef] | Unset = UNSET
        if _dependents is not UNSET:
            dependents = []
            for dependents_item_data in _dependents:
                dependents_item = ServiceDependencyRef.from_dict(dependents_item_data)

                dependents.append(dependents_item)

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_docs_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        docs_url = _parse_docs_url(d.pop("docs_url", UNSET))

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

        def _parse_metadata_json(
            data: object,
        ) -> None | ServiceDetailResponseMetadataJsonType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                metadata_json_type_0 = ServiceDetailResponseMetadataJsonType0.from_dict(
                    data
                )

                return metadata_json_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ServiceDetailResponseMetadataJsonType0 | Unset, data)

        metadata_json = _parse_metadata_json(d.pop("metadata_json", UNSET))

        _notification_channels = d.pop("notification_channels", UNSET)
        notification_channels: list[ServiceNotificationChannelBrief] | Unset = UNSET
        if _notification_channels is not UNSET:
            notification_channels = []
            for notification_channels_item_data in _notification_channels:
                notification_channels_item = ServiceNotificationChannelBrief.from_dict(
                    notification_channels_item_data
                )

                notification_channels.append(notification_channels_item)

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

        def _parse_repo_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        repo_url = _parse_repo_url(d.pop("repo_url", UNSET))

        def _parse_slack_channel(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        slack_channel = _parse_slack_channel(d.pop("slack_channel", UNSET))

        def _parse_updated_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        updated_at = _parse_updated_at(d.pop("updated_at", UNSET))

        service_detail_response = cls(
            checks_count=checks_count,
            id=id,
            is_active=is_active,
            name=name,
            organization_id=organization_id,
            slug=slug,
            tier=tier,
            checks=checks,
            created_at=created_at,
            dependencies=dependencies,
            dependents=dependents,
            description=description,
            docs_url=docs_url,
            escalation_policy_id=escalation_policy_id,
            escalation_policy_name=escalation_policy_name,
            metadata_json=metadata_json,
            notification_channels=notification_channels,
            owner_team_id=owner_team_id,
            owner_team_name=owner_team_name,
            repo_url=repo_url,
            slack_channel=slack_channel,
            updated_at=updated_at,
        )

        service_detail_response.additional_properties = d
        return service_detail_response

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
