from enum import StrEnum


class ConditionType(StrEnum):
    DATA = "data"
    DATE = "date"
    DATETIME = "datetime"
    LOCATION = "location"
    RULE = "rule"
    SCREEN_TAG = "screen_tag"
    TIME = "time"
    WEEKDAY = "weekday"

    def __str__(self) -> str:
        return str(self.value)
