from enum import StrEnum


class StorageRowArea(StrEnum):
    CONTENT = "content"
    DATA = "data"

    def __str__(self) -> str:
        return str(self.value)
