from enum import StrEnum


class SkippedReason(StrEnum):
    DELETED = "deleted"
    FAILED = "failed"
    PROCESSING = "processing"

    def __str__(self) -> str:
        return str(self.value)
