from enum import StrEnum


class CreateDataSourceInputBodyFormat(StrEnum):
    AUTO = "auto"
    CSV = "csv"
    JSON = "json"

    def __str__(self) -> str:
        return str(self.value)
