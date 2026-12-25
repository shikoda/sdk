from enum import StrEnum


class SSOConnectionOutFailure(StrEnum):
    DENIED = "denied"
    EMAIL_NOT_VERIFIED = "email_not_verified"
    EMAIL_OUTSIDE_DOMAINS = "email_outside_domains"
    EXCHANGE_FAILED = "exchange_failed"
    INVALID_TOKEN = "invalid_token"
    NO_EMAIL = "no_email"
    PROVIDER_ERROR = "provider_error"
    SUSPENDED = "suspended"

    def __str__(self) -> str:
        return str(self.value)
