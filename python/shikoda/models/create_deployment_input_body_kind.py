from enum import StrEnum


class CreateDeploymentInputBodyKind(StrEnum):
    CONTENT = "content"
    MAINTENANCE = "maintenance"
    PLAYLIST = "playlist"
    SCHEDULE = "schedule"

    def __str__(self) -> str:
        return str(self.value)
