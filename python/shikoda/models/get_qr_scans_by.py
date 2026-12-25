from enum import StrEnum


class GetQrScansBy(StrEnum):
    CODE = "code"
    DAY = "day"
    SCREEN = "screen"
    TOTAL = "total"

    def __str__(self) -> str:
        return str(self.value)
