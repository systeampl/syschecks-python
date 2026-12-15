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

    @classmethod
    def _missing_(cls, value: object) -> "PlaybookConditionOperator | None":
        # Tolerant parsing: a value the server added after this SDK was generated becomes a
        # pseudo-member (name == value) instead of raising ValueError, so older clients keep
        # working. It compares equal to its string and is cached, so the same value maps to
        # the same object; it is not listed by iteration or __members__.
        if not isinstance(value, str):
            return None
        member = str.__new__(cls, value)
        member._name_ = value
        member._value_ = value
        return cls._value2member_map_.setdefault(value, member)
