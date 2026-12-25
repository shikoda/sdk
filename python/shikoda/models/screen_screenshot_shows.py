from enum import StrEnum


class ScreenScreenshotShows(StrEnum):
    DISPLAY = "display"
    PLAYER = "player"

    def __str__(self) -> str:
        return str(self.value)
