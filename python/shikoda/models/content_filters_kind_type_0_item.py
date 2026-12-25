from enum import StrEnum


class ContentFiltersKindType0Item(StrEnum):
    AUDIO = "audio"
    COMPONENT = "component"
    DESIGN = "design"
    DOCUMENT = "document"
    FONT = "font"
    IMAGE = "image"
    RIVE = "rive"
    VIDEO = "video"
    WEB = "web"
    WIDGET = "widget"

    def __str__(self) -> str:
        return str(self.value)
