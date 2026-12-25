from enum import StrEnum


class PlanRowKind(StrEnum):
    SCREEN = "screen"
    WALL = "wall"

    def __str__(self) -> str:
        return str(self.value)
