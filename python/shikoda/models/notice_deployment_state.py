from enum import StrEnum


class NoticeDeploymentState(StrEnum):
    ENDED = "ended"
    LIVE = "live"
    REJECTED = "rejected"
    SCHEDULED = "scheduled"
    STOPPED = "stopped"
    WAITING = "waiting"

    def __str__(self) -> str:
        return str(self.value)
