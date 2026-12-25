from enum import StrEnum


class ContentVersionSummaryReason(StrEnum):
    CREATED = "created"
    EDITED = "edited"
    EXISTING = "existing"
    FAILED = "failed"
    PROCESSED = "processed"
    RENAMED = "renamed"
    REPROCESSED = "reprocessed"

    def __str__(self) -> str:
        return str(self.value)
