from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.author_ref import AuthorRef
    from ..models.webhook_attempt_headers import WebhookAttemptHeaders


T = TypeVar("T", bound="WebhookAttempt")


@_attrs_define
class WebhookAttempt:
    """
    Attributes:
        at (datetime.datetime):
        duration_ms (int):
        error (str | Unset): Why there was no answer
        headers (WebhookAttemptHeaders | Unset): The answer's headers, without cookies
        response_status (int | Unset): The answer's HTTP status
        sent_by (AuthorRef | Unset):
    """

    at: datetime.datetime
    duration_ms: int
    error: str | Unset = UNSET
    headers: WebhookAttemptHeaders | Unset = UNSET
    response_status: int | Unset = UNSET
    sent_by: AuthorRef | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        at = self.at.isoformat()

        duration_ms = self.duration_ms

        error = self.error

        headers: dict[str, Any] | Unset = UNSET
        if not isinstance(self.headers, Unset):
            headers = self.headers.to_dict()

        response_status = self.response_status

        sent_by: dict[str, Any] | Unset = UNSET
        if not isinstance(self.sent_by, Unset):
            sent_by = self.sent_by.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "at": at,
                "duration_ms": duration_ms,
            }
        )
        if error is not UNSET:
            field_dict["error"] = error
        if headers is not UNSET:
            field_dict["headers"] = headers
        if response_status is not UNSET:
            field_dict["response_status"] = response_status
        if sent_by is not UNSET:
            field_dict["sent_by"] = sent_by

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.author_ref import AuthorRef  # noqa: PLC0415
        from ..models.webhook_attempt_headers import WebhookAttemptHeaders  # noqa: PLC0415

        d = dict(src_dict)
        at = datetime.datetime.fromisoformat(d.pop("at"))

        duration_ms = d.pop("duration_ms")

        error = d.pop("error", UNSET)

        _headers = d.pop("headers", UNSET)
        headers: WebhookAttemptHeaders | Unset
        if isinstance(_headers, Unset):
            headers = UNSET
        else:
            headers = WebhookAttemptHeaders.from_dict(_headers)

        response_status = d.pop("response_status", UNSET)

        _sent_by = d.pop("sent_by", UNSET)
        sent_by: AuthorRef | Unset
        if isinstance(_sent_by, Unset):
            sent_by = UNSET
        else:
            sent_by = AuthorRef.from_dict(_sent_by)

        webhook_attempt = cls(
            at=at,
            duration_ms=duration_ms,
            error=error,
            headers=headers,
            response_status=response_status,
            sent_by=sent_by,
        )

        return webhook_attempt
