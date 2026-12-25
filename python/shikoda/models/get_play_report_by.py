from enum import StrEnum


class GetPlayReportBy(StrEnum):
    CONTENT = "content"
    DAY = "day"
    HEARD = "heard"
    HOUR_CONTENT = "hour_content"
    LOCATION = "location"
    SCREEN = "screen"
    TOTAL = "total"
    WEEKDAY_HOUR = "weekday_hour"

    def __str__(self) -> str:
        return str(self.value)
