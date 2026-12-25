from enum import StrEnum


class MemberLocale(StrEnum):
    DE = "de"
    EN = "en"
    ES = "es"
    FR = "fr"
    PT = "pt"

    def __str__(self) -> str:
        return str(self.value)
