from enum import Enum


class AuthMethod(str, Enum):
    BASIC = "BASIC"
    BEARER = "BEARER"
    NONE = "NONE"

    def __str__(self) -> str:
        return str(self.value)
