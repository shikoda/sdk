from enum import StrEnum


class DeploymentPriority(StrEnum):
    HIGH = "high"
    NORMAL = "normal"
    OVERRIDE = "override"

    def __str__(self) -> str:
        return str(self.value)
