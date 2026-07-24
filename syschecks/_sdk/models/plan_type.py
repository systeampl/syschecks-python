from enum import Enum


class PlanType(str, Enum):
    CUSTOM = "CUSTOM"
    ENTERPRISE = "ENTERPRISE"
    FREE = "FREE"
    PRO = "PRO"

    def __str__(self) -> str:
        return str(self.value)
