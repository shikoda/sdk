from enum import StrEnum


class CanvaLinkDesignType(StrEnum):
    DOC = "doc"
    EMAIL = "email"
    PRESENTATION = "presentation"
    SHEET = "sheet"
    WHITEBOARD = "whiteboard"

    def __str__(self) -> str:
        return str(self.value)
