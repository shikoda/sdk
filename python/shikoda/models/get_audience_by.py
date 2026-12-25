from enum import StrEnum


class GetAudienceBy(StrEnum):
    CONTENT = "content"
    DAY = "day"
    LOCATION = "location"
    SCREEN = "screen"
    SENSOR = "sensor"
    TOTAL = "total"
    WEEKDAY_HOUR = "weekday_hour"

    def __str__(self) -> str:
        return str(self.value)
