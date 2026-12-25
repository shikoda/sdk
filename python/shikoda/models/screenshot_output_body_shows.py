from enum import StrEnum


class ScreenshotOutputBodyShows(StrEnum):
    DISPLAY = "display"
    PLAYER = "player"

    def __str__(self) -> str:
        return str(self.value)
