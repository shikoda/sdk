from enum import StrEnum


class CanvaLinkUnavailable(StrEnum):
    DELETED = "deleted"
    EXPORT_FAILED = "export_failed"
    NO_ACCESS = "no_access"
    UNLINKED = "unlinked"

    def __str__(self) -> str:
        return str(self.value)
