from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.organization_limit_overrides_custom_features_type_0 import (
        OrganizationLimitOverridesCustomFeaturesType0,
    )


T = TypeVar("T", bound="OrganizationLimitOverrides")


@_attrs_define
class OrganizationLimitOverrides:
    """Schema for superadmin to override organization limits.

    Attributes:
        override_max_log_retention (int | None | Unset):
        override_max_session_timeout (int | None | Unset):
        override_api_rate_limit (int | None | Unset):
        custom_features (None | OrganizationLimitOverridesCustomFeaturesType0 | Unset):
    """

    override_max_log_retention: int | None | Unset = UNSET
    override_max_session_timeout: int | None | Unset = UNSET
    override_api_rate_limit: int | None | Unset = UNSET
    custom_features: None | OrganizationLimitOverridesCustomFeaturesType0 | Unset = (
        UNSET
    )
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.organization_limit_overrides_custom_features_type_0 import (
            OrganizationLimitOverridesCustomFeaturesType0,
        )

        override_max_log_retention: int | None | Unset
        if isinstance(self.override_max_log_retention, Unset):
            override_max_log_retention = UNSET
        else:
            override_max_log_retention = self.override_max_log_retention

        override_max_session_timeout: int | None | Unset
        if isinstance(self.override_max_session_timeout, Unset):
            override_max_session_timeout = UNSET
        else:
            override_max_session_timeout = self.override_max_session_timeout

        override_api_rate_limit: int | None | Unset
        if isinstance(self.override_api_rate_limit, Unset):
            override_api_rate_limit = UNSET
        else:
            override_api_rate_limit = self.override_api_rate_limit

        custom_features: dict[str, Any] | None | Unset
        if isinstance(self.custom_features, Unset):
            custom_features = UNSET
        elif isinstance(
            self.custom_features, OrganizationLimitOverridesCustomFeaturesType0
        ):
            custom_features = self.custom_features.to_dict()
        else:
            custom_features = self.custom_features

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if override_max_log_retention is not UNSET:
            field_dict["override_max_log_retention"] = override_max_log_retention
        if override_max_session_timeout is not UNSET:
            field_dict["override_max_session_timeout"] = override_max_session_timeout
        if override_api_rate_limit is not UNSET:
            field_dict["override_api_rate_limit"] = override_api_rate_limit
        if custom_features is not UNSET:
            field_dict["custom_features"] = custom_features

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.organization_limit_overrides_custom_features_type_0 import (
            OrganizationLimitOverridesCustomFeaturesType0,
        )

        d = dict(src_dict)

        def _parse_override_max_log_retention(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        override_max_log_retention = _parse_override_max_log_retention(
            d.pop("override_max_log_retention", UNSET)
        )

        def _parse_override_max_session_timeout(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        override_max_session_timeout = _parse_override_max_session_timeout(
            d.pop("override_max_session_timeout", UNSET)
        )

        def _parse_override_api_rate_limit(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        override_api_rate_limit = _parse_override_api_rate_limit(
            d.pop("override_api_rate_limit", UNSET)
        )

        def _parse_custom_features(
            data: object,
        ) -> None | OrganizationLimitOverridesCustomFeaturesType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                custom_features_type_0 = (
                    OrganizationLimitOverridesCustomFeaturesType0.from_dict(data)
                )

                return custom_features_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None | OrganizationLimitOverridesCustomFeaturesType0 | Unset, data
            )

        custom_features = _parse_custom_features(d.pop("custom_features", UNSET))

        organization_limit_overrides = cls(
            override_max_log_retention=override_max_log_retention,
            override_max_session_timeout=override_max_session_timeout,
            override_api_rate_limit=override_api_rate_limit,
            custom_features=custom_features,
        )

        organization_limit_overrides.additional_properties = d
        return organization_limit_overrides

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
