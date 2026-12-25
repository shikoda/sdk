from enum import StrEnum


class UpdateDataSourceInputBodyFormat(StrEnum):
    AUTO = "auto"
    CSV = "csv"
    JSON = "json"

    def __str__(self) -> str:
        return str(self.value)
