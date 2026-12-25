from enum import StrEnum


class PlaylistBodyKind(StrEnum):
    COLLECTION = "collection"
    GRAPH = "graph"
    SEQUENCE = "sequence"

    def __str__(self) -> str:
        return str(self.value)
