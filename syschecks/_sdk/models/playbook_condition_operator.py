from enum import Enum


class PlaybookConditionOperator(str, Enum):
    BETWEEN = "between"
    CONTAINS = "contains"
    EQUALS = "equals"
    EXISTS = "exists"
    IN = "in"
    NOT_CONTAINS = "not_contains"
    NOT_EQUALS = "not_equals"
    REGEX = "regex"

    def __str__(self) -> str:
        return str(self.value)
