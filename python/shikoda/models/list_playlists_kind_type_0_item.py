from enum import StrEnum


class ListPlaylistsKindType0Item(StrEnum):
    COLLECTION = "collection"
    GRAPH = "graph"
    SEQUENCE = "sequence"

    def __str__(self) -> str:
        return str(self.value)
