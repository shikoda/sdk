from enum import StrEnum


class StockPhotoKind(StrEnum):
    IMAGE = "image"
    RIVE = "rive"
    VIDEO = "video"

    def __str__(self) -> str:
        return str(self.value)
