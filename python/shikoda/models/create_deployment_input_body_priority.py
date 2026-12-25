from enum import StrEnum


class CreateDeploymentInputBodyPriority(StrEnum):
    HIGH = "high"
    NORMAL = "normal"
    OVERRIDE = "override"

    def __str__(self) -> str:
        return str(self.value)
