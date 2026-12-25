from enum import StrEnum


class CreateContentInputBodyKind(StrEnum):
    AUDIO = "audio"
    DOCUMENT = "document"
    IMAGE = "image"
    RIVE = "rive"
    VIDEO = "video"
    WEB = "web"

    def __str__(self) -> str:
        return str(self.value)
