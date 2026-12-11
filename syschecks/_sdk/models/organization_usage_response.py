from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.organization_usage_response_features import (
        OrganizationUsageResponseFeatures,
    )


T = TypeVar("T", bound="OrganizationUsageResponse")


@_attrs_define
class OrganizationUsageResponse:
    """Current usage vs plan limits.

    Attributes:
        channels_limit (int):
        channels_percentage (float):
        channels_used (int):
        checks_limit (int):
        checks_percentage (float):
        checks_used (int):
        features (OrganizationUsageResponseFeatures):
        members_limit (int):
        members_percentage (float):
        members_used (int):
        min_interval (int):
        pagespeed_max_locations (int):
        pagespeed_min_interval (int):
        projects_limit (int):
        projects_percentage (float):
        projects_used (int):
        escalation_policies_limit (int | Unset):  Default: -1.
        escalation_policies_used (int | Unset):  Default: 0.
        geo_max_locations (int | Unset):  Default: -1.
        layers_per_schedule_limit (int | Unset):  Default: -1.
        oncall_schedules_limit (int | Unset):  Default: -1.
        oncall_schedules_used (int | Unset):  Default: 0.
        participants_per_schedule_limit (int | Unset):  Default: -1.
    """

    channels_limit: int
    channels_percentage: float
    channels_used: int
    checks_limit: int
    checks_percentage: float
    checks_used: int
    features: OrganizationUsageResponseFeatures
    members_limit: int
    members_percentage: float
    members_used: int
    min_interval: int
    pagespeed_max_locations: int
    pagespeed_min_interval: int
    projects_limit: int
    projects_percentage: float
    projects_used: int
    escalation_policies_limit: int | Unset = -1
    escalation_policies_used: int | Unset = 0
    geo_max_locations: int | Unset = -1
    layers_per_schedule_limit: int | Unset = -1
    oncall_schedules_limit: int | Unset = -1
    oncall_schedules_used: int | Unset = 0
    participants_per_schedule_limit: int | Unset = -1
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        channels_limit = self.channels_limit

        channels_percentage = self.channels_percentage

        channels_used = self.channels_used

        checks_limit = self.checks_limit

        checks_percentage = self.checks_percentage

        checks_used = self.checks_used

        features = self.features.to_dict()

        members_limit = self.members_limit

        members_percentage = self.members_percentage

        members_used = self.members_used

        min_interval = self.min_interval

        pagespeed_max_locations = self.pagespeed_max_locations

        pagespeed_min_interval = self.pagespeed_min_interval

        projects_limit = self.projects_limit

        projects_percentage = self.projects_percentage

        projects_used = self.projects_used

        escalation_policies_limit = self.escalation_policies_limit

        escalation_policies_used = self.escalation_policies_used

        geo_max_locations = self.geo_max_locations

        layers_per_schedule_limit = self.layers_per_schedule_limit

        oncall_schedules_limit = self.oncall_schedules_limit

        oncall_schedules_used = self.oncall_schedules_used

        participants_per_schedule_limit = self.participants_per_schedule_limit

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "channels_limit": channels_limit,
                "channels_percentage": channels_percentage,
                "channels_used": channels_used,
                "checks_limit": checks_limit,
                "checks_percentage": checks_percentage,
                "checks_used": checks_used,
                "features": features,
                "members_limit": members_limit,
                "members_percentage": members_percentage,
                "members_used": members_used,
                "min_interval": min_interval,
                "pagespeed_max_locations": pagespeed_max_locations,
                "pagespeed_min_interval": pagespeed_min_interval,
                "projects_limit": projects_limit,
                "projects_percentage": projects_percentage,
                "projects_used": projects_used,
            }
        )
        if escalation_policies_limit is not UNSET:
            field_dict["escalation_policies_limit"] = escalation_policies_limit
        if escalation_policies_used is not UNSET:
            field_dict["escalation_policies_used"] = escalation_policies_used
        if geo_max_locations is not UNSET:
            field_dict["geo_max_locations"] = geo_max_locations
        if layers_per_schedule_limit is not UNSET:
            field_dict["layers_per_schedule_limit"] = layers_per_schedule_limit
        if oncall_schedules_limit is not UNSET:
            field_dict["oncall_schedules_limit"] = oncall_schedules_limit
        if oncall_schedules_used is not UNSET:
            field_dict["oncall_schedules_used"] = oncall_schedules_used
        if participants_per_schedule_limit is not UNSET:
            field_dict["participants_per_schedule_limit"] = (
                participants_per_schedule_limit
            )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.organization_usage_response_features import (
            OrganizationUsageResponseFeatures,
        )

        d = dict(src_dict)
        channels_limit = d.pop("channels_limit")

        channels_percentage = d.pop("channels_percentage")

        channels_used = d.pop("channels_used")

        checks_limit = d.pop("checks_limit")

        checks_percentage = d.pop("checks_percentage")

        checks_used = d.pop("checks_used")

        features = OrganizationUsageResponseFeatures.from_dict(d.pop("features"))

        members_limit = d.pop("members_limit")

        members_percentage = d.pop("members_percentage")

        members_used = d.pop("members_used")

        min_interval = d.pop("min_interval")

        pagespeed_max_locations = d.pop("pagespeed_max_locations")

        pagespeed_min_interval = d.pop("pagespeed_min_interval")

        projects_limit = d.pop("projects_limit")

        projects_percentage = d.pop("projects_percentage")

        projects_used = d.pop("projects_used")

        escalation_policies_limit = d.pop("escalation_policies_limit", UNSET)

        escalation_policies_used = d.pop("escalation_policies_used", UNSET)

        geo_max_locations = d.pop("geo_max_locations", UNSET)

        layers_per_schedule_limit = d.pop("layers_per_schedule_limit", UNSET)

        oncall_schedules_limit = d.pop("oncall_schedules_limit", UNSET)

        oncall_schedules_used = d.pop("oncall_schedules_used", UNSET)

        participants_per_schedule_limit = d.pop(
            "participants_per_schedule_limit", UNSET
        )

        organization_usage_response = cls(
            channels_limit=channels_limit,
            channels_percentage=channels_percentage,
            channels_used=channels_used,
            checks_limit=checks_limit,
            checks_percentage=checks_percentage,
            checks_used=checks_used,
            features=features,
            members_limit=members_limit,
            members_percentage=members_percentage,
            members_used=members_used,
            min_interval=min_interval,
            pagespeed_max_locations=pagespeed_max_locations,
            pagespeed_min_interval=pagespeed_min_interval,
            projects_limit=projects_limit,
            projects_percentage=projects_percentage,
            projects_used=projects_used,
            escalation_policies_limit=escalation_policies_limit,
            escalation_policies_used=escalation_policies_used,
            geo_max_locations=geo_max_locations,
            layers_per_schedule_limit=layers_per_schedule_limit,
            oncall_schedules_limit=oncall_schedules_limit,
            oncall_schedules_used=oncall_schedules_used,
            participants_per_schedule_limit=participants_per_schedule_limit,
        )

        organization_usage_response.additional_properties = d
        return organization_usage_response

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
