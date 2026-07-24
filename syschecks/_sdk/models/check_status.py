from enum import Enum


class CheckStatus(str, Enum):
    DEGRADED = "DEGRADED"
    DOWN = "DOWN"
    LATE = "LATE"
    NEW = "NEW"
    PAUSED = "PAUSED"
    UP = "UP"

    def __str__(self) -> str:
        return str(self.value)
