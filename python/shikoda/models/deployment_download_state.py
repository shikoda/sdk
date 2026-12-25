from enum import StrEnum


class DeploymentDownloadState(StrEnum):
    DOWNLOADING = "downloading"
    FAILED = "failed"
    NO_SPACE = "no_space"
    READY = "ready"
    WAITING = "waiting"

    def __str__(self) -> str:
        return str(self.value)
