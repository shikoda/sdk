from enum import StrEnum


class InspectDataURLOutputBodyFormat(StrEnum):
    CSV = "csv"
    ICS = "ics"
    JSON = "json"
    RSS = "rss"

    def __str__(self) -> str:
        return str(self.value)
