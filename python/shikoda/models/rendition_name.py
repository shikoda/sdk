from enum import StrEnum


class RenditionName(StrEnum):
    DISPLAY = "display"
    FILE = "file"
    PAGE = "page"
    POSTER = "poster"
    STORYBOARD = "storyboard"
    THUMBNAIL = "thumbnail"
    UNTRIMMED = "untrimmed"

    def __str__(self) -> str:
        return str(self.value)
