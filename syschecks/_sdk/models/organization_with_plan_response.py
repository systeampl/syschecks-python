from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.organization_with_plan_response_custom_features_type_0 import (
        OrganizationWithPlanResponseCustomFeaturesType0,
    )
    from ..models.organization_with_plan_response_features_type_0 import (
        OrganizationWithPlanResponseFeaturesType0,
    )
    from ..models.plan_response import PlanResponse


T = TypeVar("T", bound="OrganizationWithPlanResponse")


@_attrs_define
class OrganizationWithPlanResponse:
    """
    Attributes:
        created_at (str):
        current_check_count (int):
        current_member_count (int):
        id (int):
        name (str):
        plan (PlanResponse):
        plan_id (int):
        updated_at (str):
        billing_email (None | str | Unset):
        created_by_id (int | None | Unset):
        custom_features (None | OrganizationWithPlanResponseCustomFeaturesType0 | Unset):
        custom_max_checks (int | None | Unset):
        custom_min_interval (int | None | Unset):
        features (None | OrganizationWithPlanResponseFeaturesType0 | Unset):
        is_member (bool | Unset):  Default: True.
        member_role (None | str | Unset):
        owner_email (None | str | Unset):
        slug (None | str | Unset):
        stripe_customer_id (None | str | Unset):
        user_role (None | str | Unset):
    """

    created_at: str
    current_check_count: int
    current_member_count: int
    id: int
    name: str
    plan: PlanResponse
    plan_id: int
    updated_at: str
    billing_email: None | str | Unset = UNSET
    created_by_id: int | None | Unset = UNSET
    custom_features: None | OrganizationWithPlanResponseCustomFeaturesType0 | Unset = (
        UNSET
    )
    custom_max_checks: int | None | Unset = UNSET
    custom_min_interval: int | None | Unset = UNSET
    features: None | OrganizationWithPlanResponseFeaturesType0 | Unset = UNSET
    is_member: bool | Unset = True
    member_role: None | str | Unset = UNSET
    owner_email: None | str | Unset = UNSET
    slug: None | str | Unset = UNSET
    stripe_customer_id: None | str | Unset = UNSET
    user_role: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.organization_with_plan_response_custom_features_type_0 import (
            OrganizationWithPlanResponseCustomFeaturesType0,
        )
        from ..models.organization_with_plan_response_features_type_0 import (
            OrganizationWithPlanResponseFeaturesType0,
        )

        created_at = self.created_at

        current_check_count = self.current_check_count

        current_member_count = self.current_member_count

        id = self.id

        name = self.name

        plan = self.plan.to_dict()

        plan_id = self.plan_id

        updated_at = self.updated_at

        billing_email: None | str | Unset
        if isinstance(self.billing_email, Unset):
            billing_email = UNSET
        else:
            billing_email = self.billing_email

        created_by_id: int | None | Unset
        if isinstance(self.created_by_id, Unset):
            created_by_id = UNSET
        else:
            created_by_id = self.created_by_id

        custom_features: dict[str, Any] | None | Unset
        if isinstance(self.custom_features, Unset):
            custom_features = UNSET
        elif isinstance(
            self.custom_features, OrganizationWithPlanResponseCustomFeaturesType0
        ):
            custom_features = self.custom_features.to_dict()
        else:
            custom_features = self.custom_features

        custom_max_checks: int | None | Unset
        if isinstance(self.custom_max_checks, Unset):
            custom_max_checks = UNSET
        else:
            custom_max_checks = self.custom_max_checks

        custom_min_interval: int | None | Unset
        if isinstance(self.custom_min_interval, Unset):
            custom_min_interval = UNSET
        else:
            custom_min_interval = self.custom_min_interval

        features: dict[str, Any] | None | Unset
        if isinstance(self.features, Unset):
            features = UNSET
        elif isinstance(self.features, OrganizationWithPlanResponseFeaturesType0):
            features = self.features.to_dict()
        else:
            features = self.features

        is_member = self.is_member

        member_role: None | str | Unset
        if isinstance(self.member_role, Unset):
            member_role = UNSET
        else:
            member_role = self.member_role

        owner_email: None | str | Unset
        if isinstance(self.owner_email, Unset):
            owner_email = UNSET
        else:
            owner_email = self.owner_email

        slug: None | str | Unset
        if isinstance(self.slug, Unset):
            slug = UNSET
        else:
            slug = self.slug

        stripe_customer_id: None | str | Unset
        if isinstance(self.stripe_customer_id, Unset):
            stripe_customer_id = UNSET
        else:
            stripe_customer_id = self.stripe_customer_id

        user_role: None | str | Unset
        if isinstance(self.user_role, Unset):
            user_role = UNSET
        else:
            user_role = self.user_role

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "created_at": created_at,
                "current_check_count": current_check_count,
                "current_member_count": current_member_count,
                "id": id,
                "name": name,
                "plan": plan,
                "plan_id": plan_id,
                "updated_at": updated_at,
            }
        )
        if billing_email is not UNSET:
            field_dict["billing_email"] = billing_email
        if created_by_id is not UNSET:
            field_dict["created_by_id"] = created_by_id
        if custom_features is not UNSET:
            field_dict["custom_features"] = custom_features
        if custom_max_checks is not UNSET:
            field_dict["custom_max_checks"] = custom_max_checks
        if custom_min_interval is not UNSET:
            field_dict["custom_min_interval"] = custom_min_interval
        if features is not UNSET:
            field_dict["features"] = features
        if is_member is not UNSET:
            field_dict["is_member"] = is_member
        if member_role is not UNSET:
            field_dict["member_role"] = member_role
        if owner_email is not UNSET:
            field_dict["owner_email"] = owner_email
        if slug is not UNSET:
            field_dict["slug"] = slug
        if stripe_customer_id is not UNSET:
            field_dict["stripe_customer_id"] = stripe_customer_id
        if user_role is not UNSET:
            field_dict["user_role"] = user_role

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.organization_with_plan_response_custom_features_type_0 import (
            OrganizationWithPlanResponseCustomFeaturesType0,
        )
        from ..models.organization_with_plan_response_features_type_0 import (
            OrganizationWithPlanResponseFeaturesType0,
        )
        from ..models.plan_response import PlanResponse

        d = dict(src_dict)
        created_at = d.pop("created_at")

        current_check_count = d.pop("current_check_count")

        current_member_count = d.pop("current_member_count")

        id = d.pop("id")

        name = d.pop("name")

        plan = PlanResponse.from_dict(d.pop("plan"))

        plan_id = d.pop("plan_id")

        updated_at = d.pop("updated_at")

        def _parse_billing_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        billing_email = _parse_billing_email(d.pop("billing_email", UNSET))

        def _parse_created_by_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        created_by_id = _parse_created_by_id(d.pop("created_by_id", UNSET))

        def _parse_custom_features(
            data: object,
        ) -> None | OrganizationWithPlanResponseCustomFeaturesType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                custom_features_type_0 = (
                    OrganizationWithPlanResponseCustomFeaturesType0.from_dict(data)
                )

                return custom_features_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None | OrganizationWithPlanResponseCustomFeaturesType0 | Unset, data
            )

        custom_features = _parse_custom_features(d.pop("custom_features", UNSET))

        def _parse_custom_max_checks(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        custom_max_checks = _parse_custom_max_checks(d.pop("custom_max_checks", UNSET))

        def _parse_custom_min_interval(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        custom_min_interval = _parse_custom_min_interval(
            d.pop("custom_min_interval", UNSET)
        )

        def _parse_features(
            data: object,
        ) -> None | OrganizationWithPlanResponseFeaturesType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                features_type_0 = OrganizationWithPlanResponseFeaturesType0.from_dict(
                    data
                )

                return features_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | OrganizationWithPlanResponseFeaturesType0 | Unset, data)

        features = _parse_features(d.pop("features", UNSET))

        is_member = d.pop("is_member", UNSET)

        def _parse_member_role(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        member_role = _parse_member_role(d.pop("member_role", UNSET))

        def _parse_owner_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        owner_email = _parse_owner_email(d.pop("owner_email", UNSET))

        def _parse_slug(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        slug = _parse_slug(d.pop("slug", UNSET))

        def _parse_stripe_customer_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        stripe_customer_id = _parse_stripe_customer_id(
            d.pop("stripe_customer_id", UNSET)
        )

        def _parse_user_role(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        user_role = _parse_user_role(d.pop("user_role", UNSET))

        organization_with_plan_response = cls(
            created_at=created_at,
            current_check_count=current_check_count,
            current_member_count=current_member_count,
            id=id,
            name=name,
            plan=plan,
            plan_id=plan_id,
            updated_at=updated_at,
            billing_email=billing_email,
            created_by_id=created_by_id,
            custom_features=custom_features,
            custom_max_checks=custom_max_checks,
            custom_min_interval=custom_min_interval,
            features=features,
            is_member=is_member,
            member_role=member_role,
            owner_email=owner_email,
            slug=slug,
            stripe_customer_id=stripe_customer_id,
            user_role=user_role,
        )

        organization_with_plan_response.additional_properties = d
        return organization_with_plan_response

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
