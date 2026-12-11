from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.organization_update_custom_features_type_0 import (
        OrganizationUpdateCustomFeaturesType0,
    )


T = TypeVar("T", bound="OrganizationUpdate")


@_attrs_define
class OrganizationUpdate:
    """
    Attributes:
        billing_email (None | str | Unset):
        custom_features (None | OrganizationUpdateCustomFeaturesType0 | Unset):
        custom_max_checks (int | None | Unset):
        custom_min_interval (int | None | Unset):
        name (None | str | Unset):
        plan_id (int | None | Unset):
        slug (None | str | Unset):
    """

    billing_email: None | str | Unset = UNSET
    custom_features: None | OrganizationUpdateCustomFeaturesType0 | Unset = UNSET
    custom_max_checks: int | None | Unset = UNSET
    custom_min_interval: int | None | Unset = UNSET
    name: None | str | Unset = UNSET
    plan_id: int | None | Unset = UNSET
    slug: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.organization_update_custom_features_type_0 import (
            OrganizationUpdateCustomFeaturesType0,
        )

        billing_email: None | str | Unset
        if isinstance(self.billing_email, Unset):
            billing_email = UNSET
        else:
            billing_email = self.billing_email

        custom_features: dict[str, Any] | None | Unset
        if isinstance(self.custom_features, Unset):
            custom_features = UNSET
        elif isinstance(self.custom_features, OrganizationUpdateCustomFeaturesType0):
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

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        plan_id: int | None | Unset
        if isinstance(self.plan_id, Unset):
            plan_id = UNSET
        else:
            plan_id = self.plan_id

        slug: None | str | Unset
        if isinstance(self.slug, Unset):
            slug = UNSET
        else:
            slug = self.slug

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if billing_email is not UNSET:
            field_dict["billing_email"] = billing_email
        if custom_features is not UNSET:
            field_dict["custom_features"] = custom_features
        if custom_max_checks is not UNSET:
            field_dict["custom_max_checks"] = custom_max_checks
        if custom_min_interval is not UNSET:
            field_dict["custom_min_interval"] = custom_min_interval
        if name is not UNSET:
            field_dict["name"] = name
        if plan_id is not UNSET:
            field_dict["plan_id"] = plan_id
        if slug is not UNSET:
            field_dict["slug"] = slug

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.organization_update_custom_features_type_0 import (
            OrganizationUpdateCustomFeaturesType0,
        )

        d = dict(src_dict)

        def _parse_billing_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        billing_email = _parse_billing_email(d.pop("billing_email", UNSET))

        def _parse_custom_features(
            data: object,
        ) -> None | OrganizationUpdateCustomFeaturesType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                custom_features_type_0 = (
                    OrganizationUpdateCustomFeaturesType0.from_dict(data)
                )

                return custom_features_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | OrganizationUpdateCustomFeaturesType0 | Unset, data)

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

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_plan_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        plan_id = _parse_plan_id(d.pop("plan_id", UNSET))

        def _parse_slug(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        slug = _parse_slug(d.pop("slug", UNSET))

        organization_update = cls(
            billing_email=billing_email,
            custom_features=custom_features,
            custom_max_checks=custom_max_checks,
            custom_min_interval=custom_min_interval,
            name=name,
            plan_id=plan_id,
            slug=slug,
        )

        organization_update.additional_properties = d
        return organization_update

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
