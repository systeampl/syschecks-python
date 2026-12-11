from enum import Enum


class OrganizationSettingsUpdateSsoDefaultRole(str, Enum):
    MEMBER = "MEMBER"
    VIEWER = "VIEWER"

    def __str__(self) -> str:
        return str(self.value)
