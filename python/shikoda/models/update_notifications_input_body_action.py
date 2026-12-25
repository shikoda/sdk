from enum import StrEnum


class UpdateNotificationsInputBodyAction(StrEnum):
    DELETE = "delete"
    READ = "read"
    UNREAD = "unread"

    def __str__(self) -> str:
        return str(self.value)
