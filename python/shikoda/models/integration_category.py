from enum import StrEnum


class IntegrationCategory(StrEnum):
    ANALYTICS = "analytics"
    CONTENT = "content"
    DEVICES = "devices"
    NOTIFICATIONS = "notifications"
    QUEUES = "queues"

    def __str__(self) -> str:
        return str(self.value)
