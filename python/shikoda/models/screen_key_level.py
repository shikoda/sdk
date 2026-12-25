from enum import StrEnum


class ScreenKeyLevel(StrEnum):
    HARDWARE = "hardware"
    OS = "os"
    SOFTWARE = "software"

    def __str__(self) -> str:
        return str(self.value)
