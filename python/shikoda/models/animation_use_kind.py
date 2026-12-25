from enum import StrEnum


class AnimationUseKind(StrEnum):
    COMPONENT = "component"
    DESIGN = "design"

    def __str__(self) -> str:
        return str(self.value)
