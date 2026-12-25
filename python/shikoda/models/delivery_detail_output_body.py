from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..models.delivery_detail_output_body_status import DeliveryDetailOutputBodyStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.webhook_attempt import WebhookAttempt


T = TypeVar("T", bound="DeliveryDetailOutputBody")


@_attrs_define
class DeliveryDetailOutputBody:
    """
    Attributes:
        attempts (int):
        created_at (datetime.datetime):
        id (UUID): Sent as Shikoda-Webhook-Id
        payload (Any): The body sent
        status (DeliveryDetailOutputBodyStatus):
        tries (list[WebhookAttempt] | None): Oldest first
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
    status: DeliveryDetailOutputBodyStatus
    tries: list[WebhookAttempt] | None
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

        tries: list[dict[str, Any]] | None
        if isinstance(self.tries, list):
            tries = []
            for tries_type_0_item_data in self.tries:
                tries_type_0_item = tries_type_0_item_data.to_dict()
                tries.append(tries_type_0_item)

        else:
            tries = self.tries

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
                "tries": tries,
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
        from ..models.webhook_attempt import WebhookAttempt  # noqa: PLC0415

        d = dict(src_dict)
        attempts = d.pop("attempts")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        id = UUID(d.pop("id"))

        payload = d.pop("payload")

        status = DeliveryDetailOutputBodyStatus(d.pop("status"))

        def _parse_tries(data: object) -> list[WebhookAttempt] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                tries_type_0 = []
                _tries_type_0 = data
                for tries_type_0_item_data in _tries_type_0:
                    tries_type_0_item = WebhookAttempt.from_dict(tries_type_0_item_data)

                    tries_type_0.append(tries_type_0_item)

                return tries_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[WebhookAttempt] | None, data)

        tries = _parse_tries(d.pop("tries"))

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

        delivery_detail_output_body = cls(
            attempts=attempts,
            created_at=created_at,
            id=id,
            payload=payload,
            status=status,
            tries=tries,
            type_=type_,
            updated_at=updated_at,
            schema=schema,
            duration_ms=duration_ms,
            error=error,
            next_attempt_at=next_attempt_at,
            response_status=response_status,
        )

        return delivery_detail_output_body
