from enum import StrEnum


class CreateDesignInputBodyKind(StrEnum):
    COMPONENT = "component"
    DESIGN = "design"
    WIDGET = "widget"

    def __str__(self) -> str:
        return str(self.value)
