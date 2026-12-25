from enum import StrEnum


class ConditionOp(StrEnum):
    CONTAINS = "contains"
    EQ = "eq"
    GT = "gt"
    LT = "lt"
    NE = "ne"

    def __str__(self) -> str:
        return str(self.value)
