from enum import Enum


class UserRole(str, Enum):
    ADMIN = "ADMIN"
    SUPERADMIN = "SUPERADMIN"
    USER = "USER"

    def __str__(self) -> str:
        return str(self.value)
