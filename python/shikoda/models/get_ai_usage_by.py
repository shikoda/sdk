from enum import StrEnum


class GetAiUsageBy(StrEnum):
    DAY = "day"
    TOTAL = "total"
    USER = "user"

    def __str__(self) -> str:
        return str(self.value)
