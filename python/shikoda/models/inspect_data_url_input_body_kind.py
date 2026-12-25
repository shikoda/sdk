from enum import StrEnum


class InspectDataURLInputBodyKind(StrEnum):
    CALENDAR = "calendar"
    RSS = "rss"
    URL = "url"

    def __str__(self) -> str:
        return str(self.value)
