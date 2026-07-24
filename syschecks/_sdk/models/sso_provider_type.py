from enum import Enum


class SSOProviderType(str, Enum):
    GITHUB = "GITHUB"
    GOOGLE = "GOOGLE"
    OIDC = "OIDC"
    SAML = "SAML"

    def __str__(self) -> str:
        return str(self.value)
