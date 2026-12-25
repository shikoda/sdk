from enum import StrEnum


class MemberAccountTwoFactorType0Item(StrEnum):
    AUTHENTICATOR = "authenticator"
    PASSKEY = "passkey"

    def __str__(self) -> str:
        return str(self.value)
