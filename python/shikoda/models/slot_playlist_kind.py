from enum import StrEnum


class SlotPlaylistKind(StrEnum):
    COLLECTION = "collection"
    GRAPH = "graph"
    SEQUENCE = "sequence"

    def __str__(self) -> str:
        return str(self.value)
