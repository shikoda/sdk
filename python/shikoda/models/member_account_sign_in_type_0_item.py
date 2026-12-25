from enum import StrEnum


class MemberAccountSignInType0Item(StrEnum):
    GOOGLE = "google"
    MICROSOFT = "microsoft"
    PASSWORD = "password"
    SSO = "sso"

    def __str__(self) -> str:
        return str(self.value)
