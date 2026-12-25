from enum import StrEnum


class ContentUseKind(StrEnum):
    ANIMATION = "animation"
    BRAND_KIT = "brand_kit"
    DEPLOYMENT = "deployment"
    DESIGN = "design"
    PLAYLIST = "playlist"

    def __str__(self) -> str:
        return str(self.value)
