from enum import StrEnum


class ColumnType(StrEnum):
    BOOL = "bool"
    IMAGE = "image"
    NUMBER = "number"
    TEXT = "text"

    def __str__(self) -> str:
        return str(self.value)
