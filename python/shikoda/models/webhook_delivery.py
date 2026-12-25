from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.webhook_delivery_status import WebhookDeliveryStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="WebhookDelivery")


@_attrs_define
class WebhookDelivery:
    """
    Attributes:
        attempts (int):
        created_at (datetime.datetime):
        id (UUID): Sent as Shikoda-Webhook-Id
        payload (Any): The body sent
        status (WebhookDeliveryStatus):
        type_ (str):
        updated_at (datetime.datetime):
        schema (str | Unset): A URL to the JSON Schema for this object.
        duration_ms (int | Unset):
        error (str | Unset): Why the last try got no answer
        next_attempt_at (datetime.datetime | Unset):
        response_status (int | Unset): The last try's HTTP status
    """

    attempts: int
    created_at: datetime.datetime
    id: UUID
    payload: Any
    status: WebhookDeliveryStatus
    type_: str
    updated_at: datetime.datetime
    schema: str | Unset = UNSET
    duration_ms: int | Unset = UNSET
    error: str | Unset = UNSET
    next_attempt_at: datetime.datetime | Unset = UNSET
    response_status: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        attempts = self.attempts

        created_at = self.created_at.isoformat()

        id = str(self.id)

        payload = self.payload

        status = self.status.value

        type_ = self.type_

        updated_at = self.updated_at.isoformat()

        schema = self.schema

        duration_ms = self.duration_ms

        error = self.error

        next_attempt_at: str | Unset = UNSET
        if not isinstance(self.next_attempt_at, Unset):
            next_attempt_at = self.next_attempt_at.isoformat()

        response_status = self.response_status

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "attempts": attempts,
                "created_at": created_at,
                "id": id,
                "payload": payload,
                "status": status,
                "type": type_,
                "updated_at": updated_at,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if duration_ms is not UNSET:
            field_dict["duration_ms"] = duration_ms
        if error is not UNSET:
            field_dict["error"] = error
        if next_attempt_at is not UNSET:
            field_dict["next_attempt_at"] = next_attempt_at
        if response_status is not UNSET:
            field_dict["response_status"] = response_status

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        attempts = d.pop("attempts")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        id = UUID(d.pop("id"))

        payload = d.pop("payload")

        status = WebhookDeliveryStatus(d.pop("status"))

        type_ = d.pop("type")

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        schema = d.pop("$schema", UNSET)

        duration_ms = d.pop("duration_ms", UNSET)

        error = d.pop("error", UNSET)

        _next_attempt_at = d.pop("next_attempt_at", UNSET)
        next_attempt_at: datetime.datetime | Unset
        if isinstance(_next_attempt_at, Unset):
            next_attempt_at = UNSET
        else:
            next_attempt_at = datetime.datetime.fromisoformat(_next_attempt_at)

        response_status = d.pop("response_status", UNSET)

        webhook_delivery = cls(
            attempts=attempts,
            created_at=created_at,
            id=id,
            payload=payload,
            status=status,
            type_=type_,
            updated_at=updated_at,
            schema=schema,
            duration_ms=duration_ms,
            error=error,
            next_attempt_at=next_attempt_at,
            response_status=response_status,
        )

        return webhook_delivery
