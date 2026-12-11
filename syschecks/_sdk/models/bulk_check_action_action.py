from enum import Enum


class BulkCheckActionAction(str, Enum):
    DELETE = "delete"
    MOVE = "move"
    PAUSE = "pause"
    RESUME = "resume"

    def __str__(self) -> str:
        return str(self.value)
