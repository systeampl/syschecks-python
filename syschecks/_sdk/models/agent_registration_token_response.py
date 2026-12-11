from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

T = TypeVar("T", bound="AgentRegistrationTokenResponse")


@_attrs_define
class AgentRegistrationTokenResponse:
    """
    Attributes:
        expires_at (str):
        install_curl (str):
        install_docker (str):
        token (str):
    """

    expires_at: str
    install_curl: str
    install_docker: str
    token: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        expires_at = self.expires_at

        install_curl = self.install_curl

        install_docker = self.install_docker

        token = self.token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "expires_at": expires_at,
                "install_curl": install_curl,
                "install_docker": install_docker,
                "token": token,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        expires_at = d.pop("expires_at")

        install_curl = d.pop("install_curl")

        install_docker = d.pop("install_docker")

        token = d.pop("token")

        agent_registration_token_response = cls(
            expires_at=expires_at,
            install_curl=install_curl,
            install_docker=install_docker,
            token=token,
        )

        agent_registration_token_response.additional_properties = d
        return agent_registration_token_response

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
