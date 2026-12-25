from enum import StrEnum


class NotificationType(StrEnum):
    CANVA_AVAILABLE = "canva_available"
    CANVA_UNAVAILABLE = "canva_unavailable"
    CONTENT_FAILED = "content_failed"
    DATA_SOURCE_AVAILABLE = "data_source_available"
    DATA_SOURCE_UNAVAILABLE = "data_source_unavailable"
    DEPLOYMENT_APPROVED = "deployment_approved"
    DEPLOYMENT_REJECTED = "deployment_rejected"
    DEPLOYMENT_WAITING = "deployment_waiting"
    HUB_OFFLINE = "hub_offline"
    HUB_ONLINE = "hub_online"
    INVITATION_ACCEPTED = "invitation_accepted"
    INVITATION_DECLINED = "invitation_declined"
    INVITATION_RECEIVED = "invitation_received"
    MEMBER_ADDED = "member_added"
    SCREEN_DOWNLOAD_FAILED = "screen_download_failed"
    SCREEN_HOT = "screen_hot"
    SCREEN_LOW_STORAGE = "screen_low_storage"
    SCREEN_OFFLINE = "screen_offline"
    SCREEN_ONLINE = "screen_online"
    SCREEN_STOPPING = "screen_stopping"
    WEBHOOK_DISABLED = "webhook_disabled"

    def __str__(self) -> str:
        return str(self.value)
