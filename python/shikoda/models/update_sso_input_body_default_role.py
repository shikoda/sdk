from enum import StrEnum


class UpdateSSOInputBodyDefaultRole(StrEnum):
    CUSTOM = "custom"
    MEMBER = "member"
    NONE = "none"
    VIEWER = "viewer"

    def __str__(self) -> str:
        return str(self.value)
