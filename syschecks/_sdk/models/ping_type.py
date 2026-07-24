from enum import Enum


class PingType(str, Enum):
    FAIL = "FAIL"
    LOG = "LOG"
    START = "START"
    SUCCESS = "SUCCESS"

    def __str__(self) -> str:
        return str(self.value)
