from enum import StrEnum


class CreateDataSourceInputBodyKind(StrEnum):
    CALENDAR = "calendar"
    MOVIIK = "moviik"
    RSS = "rss"
    SHEETS = "sheets"
    SQUARE = "square"
    TABLE = "table"
    URL = "url"

    def __str__(self) -> str:
        return str(self.value)
