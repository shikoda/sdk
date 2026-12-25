from enum import StrEnum


class PlayerEventKind(StrEnum):
    STOPPING = "stopping"
    UPDATED = "updated"
    UPDATE_FAILED = "update_failed"

    def __str__(self) -> str:
        return str(self.value)
