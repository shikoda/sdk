from enum import StrEnum


class OrganizationRole(StrEnum):
    ADMIN = "admin"
    CUSTOM = "custom"
    MEMBER = "member"
    NONE = "none"
    OWNER = "owner"
    VIEWER = "viewer"

    def __str__(self) -> str:
        return str(self.value)
