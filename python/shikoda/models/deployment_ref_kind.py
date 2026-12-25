from enum import StrEnum


class DeploymentRefKind(StrEnum):
    ALERT = "alert"
    CONTENT = "content"
    MAINTENANCE = "maintenance"
    PLAYLIST = "playlist"
    SCHEDULE = "schedule"

    def __str__(self) -> str:
        return str(self.value)
