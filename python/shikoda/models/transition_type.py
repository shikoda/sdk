from enum import StrEnum


class TransitionType(StrEnum):
    COVER = "cover"
    CUT = "cut"
    FADE = "fade"
    FADE_COLOR = "fade-color"
    RANDOM = "random"
    SLIDE = "slide"
    WIPE = "wipe"
    ZOOM = "zoom"

    def __str__(self) -> str:
        return str(self.value)
