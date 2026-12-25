from enum import StrEnum


class ImportStockInputBodyProvider(StrEnum):
    GIPHY = "giphy"
    OPENVERSE = "openverse"
    PEXELS = "pexels"
    PEXELS_VIDEO = "pexels-video"
    PIXABAY = "pixabay"
    PIXABAY_VIDEO = "pixabay-video"
    RIVE = "rive"

    def __str__(self) -> str:
        return str(self.value)
