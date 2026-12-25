from enum import StrEnum


class FailureStep(StrEnum):
    CONNECTION = "connection"
    DOWNLOAD = "download"
    EXPORT = "export"
    GET = "get"
    TOKEN = "token"

    def __str__(self) -> str:
        return str(self.value)
