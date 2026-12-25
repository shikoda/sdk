from enum import StrEnum


class PlanSegmentKind(StrEnum):
    ALERT = "alert"
    CONTENT = "content"
    DESIGN = "design"
    MAINTENANCE = "maintenance"
    NOTHING = "nothing"
    PLAYLIST = "playlist"

    def __str__(self) -> str:
        return str(self.value)
