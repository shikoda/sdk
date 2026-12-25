from enum import StrEnum


class DefScope(StrEnum):
    LOCATION = "location"
    ORGANIZATION = "organization"

    def __str__(self) -> str:
        return str(self.value)
