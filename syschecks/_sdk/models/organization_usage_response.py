from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.organization_usage_response_features import (
        OrganizationUsageResponseFeatures,
    )


T = TypeVar("T", bound="OrganizationUsageResponse")


@_attrs_define
class OrganizationUsageResponse:
    """Current usage vs plan limits.

    Attributes:
        checks_used (int):
        checks_limit (int):
        checks_percentage (float):
        members_used (int):
        members_limit (int):
        members_percentage (float):
        projects_used (int):
        projects_limit (int):
        projects_percentage (float):
        channels_used (int):
        channels_limit (int):
        channels_percentage (float):
        min_interval (int):
        pagespeed_max_locations (int):
        pagespeed_min_interval (int):
        features (OrganizationUsageResponseFeatures):
    """

    checks_used: int
    checks_limit: int
    checks_percentage: float
    members_used: int
    members_limit: int
    members_percentage: float
    projects_used: int
    projects_limit: int
    projects_percentage: float
    channels_used: int
    channels_limit: int
    channels_percentage: float
    min_interval: int
    pagespeed_max_locations: int
    pagespeed_min_interval: int
    features: OrganizationUsageResponseFeatures
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        checks_used = self.checks_used

        checks_limit = self.checks_limit

        checks_percentage = self.checks_percentage

        members_used = self.members_used

        members_limit = self.members_limit

        members_percentage = self.members_percentage

        projects_used = self.projects_used

        projects_limit = self.projects_limit

        projects_percentage = self.projects_percentage

        channels_used = self.channels_used

        channels_limit = self.channels_limit

        channels_percentage = self.channels_percentage

        min_interval = self.min_interval

        pagespeed_max_locations = self.pagespeed_max_locations

        pagespeed_min_interval = self.pagespeed_min_interval

        features = self.features.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "checks_used": checks_used,
                "checks_limit": checks_limit,
                "checks_percentage": checks_percentage,
                "members_used": members_used,
                "members_limit": members_limit,
                "members_percentage": members_percentage,
                "projects_used": projects_used,
                "projects_limit": projects_limit,
                "projects_percentage": projects_percentage,
                "channels_used": channels_used,
                "channels_limit": channels_limit,
                "channels_percentage": channels_percentage,
                "min_interval": min_interval,
                "pagespeed_max_locations": pagespeed_max_locations,
                "pagespeed_min_interval": pagespeed_min_interval,
                "features": features,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.organization_usage_response_features import (
            OrganizationUsageResponseFeatures,
        )

        d = dict(src_dict)
        checks_used = d.pop("checks_used")

        checks_limit = d.pop("checks_limit")

        checks_percentage = d.pop("checks_percentage")

        members_used = d.pop("members_used")

        members_limit = d.pop("members_limit")

        members_percentage = d.pop("members_percentage")

        projects_used = d.pop("projects_used")

        projects_limit = d.pop("projects_limit")

        projects_percentage = d.pop("projects_percentage")

        channels_used = d.pop("channels_used")

        channels_limit = d.pop("channels_limit")

        channels_percentage = d.pop("channels_percentage")

        min_interval = d.pop("min_interval")

        pagespeed_max_locations = d.pop("pagespeed_max_locations")

        pagespeed_min_interval = d.pop("pagespeed_min_interval")

        features = OrganizationUsageResponseFeatures.from_dict(d.pop("features"))

        organization_usage_response = cls(
            checks_used=checks_used,
            checks_limit=checks_limit,
            checks_percentage=checks_percentage,
            members_used=members_used,
            members_limit=members_limit,
            members_percentage=members_percentage,
            projects_used=projects_used,
            projects_limit=projects_limit,
            projects_percentage=projects_percentage,
            channels_used=channels_used,
            channels_limit=channels_limit,
            channels_percentage=channels_percentage,
            min_interval=min_interval,
            pagespeed_max_locations=pagespeed_max_locations,
            pagespeed_min_interval=pagespeed_min_interval,
            features=features,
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
