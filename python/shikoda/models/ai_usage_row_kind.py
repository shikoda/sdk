from enum import StrEnum


class AIUsageRowKind(StrEnum):
    ASSISTANT = "assistant"
    DESCRIBE = "describe"
    EMBED = "embed"
    SEARCH = "search"

    def __str__(self) -> str:
        return str(self.value)
