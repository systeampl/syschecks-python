from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.platform_stats_response_checks_by_plan import (
        PlatformStatsResponseChecksByPlan,
    )
    from ..models.platform_stats_response_users_by_plan import (
        PlatformStatsResponseUsersByPlan,
    )


T = TypeVar("T", bound="PlatformStatsResponse")


@_attrs_define
class PlatformStatsResponse:
    """Platform-wide statistics for superadmin.

    Attributes:
        total_users (int):
        active_users (int):
        total_organizations (int):
        total_checks (int):
        active_checks (int):
        total_projects (int):
        checks_by_plan (PlatformStatsResponseChecksByPlan):
        users_by_plan (PlatformStatsResponseUsersByPlan):
        recent_signups (int):
    """

    total_users: int
    active_users: int
    total_organizations: int
    total_checks: int
    active_checks: int
    total_projects: int
    checks_by_plan: PlatformStatsResponseChecksByPlan
    users_by_plan: PlatformStatsResponseUsersByPlan
    recent_signups: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        total_users = self.total_users

        active_users = self.active_users

        total_organizations = self.total_organizations

        total_checks = self.total_checks

        active_checks = self.active_checks

        total_projects = self.total_projects

        checks_by_plan = self.checks_by_plan.to_dict()

        users_by_plan = self.users_by_plan.to_dict()

        recent_signups = self.recent_signups

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "total_users": total_users,
                "active_users": active_users,
                "total_organizations": total_organizations,
                "total_checks": total_checks,
                "active_checks": active_checks,
                "total_projects": total_projects,
                "checks_by_plan": checks_by_plan,
                "users_by_plan": users_by_plan,
                "recent_signups": recent_signups,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.platform_stats_response_checks_by_plan import (
            PlatformStatsResponseChecksByPlan,
        )
        from ..models.platform_stats_response_users_by_plan import (
            PlatformStatsResponseUsersByPlan,
        )

        d = dict(src_dict)
        total_users = d.pop("total_users")

        active_users = d.pop("active_users")

        total_organizations = d.pop("total_organizations")

        total_checks = d.pop("total_checks")

        active_checks = d.pop("active_checks")

        total_projects = d.pop("total_projects")

        checks_by_plan = PlatformStatsResponseChecksByPlan.from_dict(
            d.pop("checks_by_plan")
        )

        users_by_plan = PlatformStatsResponseUsersByPlan.from_dict(
            d.pop("users_by_plan")
        )

        recent_signups = d.pop("recent_signups")

        platform_stats_response = cls(
            total_users=total_users,
            active_users=active_users,
            total_organizations=total_organizations,
            total_checks=total_checks,
            active_checks=active_checks,
            total_projects=total_projects,
            checks_by_plan=checks_by_plan,
            users_by_plan=users_by_plan,
            recent_signups=recent_signups,
        )

        platform_stats_response.additional_properties = d
        return platform_stats_response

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
