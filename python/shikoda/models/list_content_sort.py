from enum import StrEnum


class ListContentSort(StrEnum):
    ADDED = "added"
    DURATION = "duration"
    KIND = "kind"
    MODIFIED = "modified"
    NAME = "name"
    SIZE = "size"

    def __str__(self) -> str:
        return str(self.value)
