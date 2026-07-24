from enum import Enum


class ScheduleType(str, Enum):
    CRON = "CRON"
    INTERVAL = "INTERVAL"

    def __str__(self) -> str:
        return str(self.value)
