from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.author_ref import AuthorRef
    from ..models.webhook_delivery import WebhookDelivery


T = TypeVar("T", bound="WebhookSecretOutputBody")


@_attrs_define
class WebhookSecretOutputBody:
    """
    Attributes:
        active (bool): False when turned off, by someone or after failing
        created_at (datetime.datetime):
        events (list[str] | None): The events it gets; empty: all of them
        failures (int): Deliveries in a row that failed every try
        id (UUID):
        secret (str): The signing secret (whsec_…). Shown only now
        url (str):
        schema (str | Unset): A URL to the JSON Schema for this object.
        created_by (AuthorRef | Unset):
        last_delivery (WebhookDelivery | Unset):
    """

    active: bool
    created_at: datetime.datetime
    events: list[str] | None
    failures: int
    id: UUID
    secret: str
    url: str
    schema: str | Unset = UNSET
    created_by: AuthorRef | Unset = UNSET
    last_delivery: WebhookDelivery | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        active = self.active

        created_at = self.created_at.isoformat()

        events: list[str] | None
        if isinstance(self.events, list):
            events = self.events

        else:
            events = self.events

        failures = self.failures

        id = str(self.id)

        secret = self.secret

        url = self.url

        schema = self.schema

        created_by: dict[str, Any] | Unset = UNSET
        if not isinstance(self.created_by, Unset):
            created_by = self.created_by.to_dict()

        last_delivery: dict[str, Any] | Unset = UNSET
        if not isinstance(self.last_delivery, Unset):
            last_delivery = self.last_delivery.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "active": active,
                "created_at": created_at,
                "events": events,
                "failures": failures,
                "id": id,
                "secret": secret,
                "url": url,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if created_by is not UNSET:
            field_dict["created_by"] = created_by
        if last_delivery is not UNSET:
            field_dict["last_delivery"] = last_delivery

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.author_ref import AuthorRef  # noqa: PLC0415
        from ..models.webhook_delivery import WebhookDelivery  # noqa: PLC0415

        d = dict(src_dict)
        active = d.pop("active")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        def _parse_events(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                events_type_0 = cast(list[str], data)

                return events_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        events = _parse_events(d.pop("events"))

        failures = d.pop("failures")

        id = UUID(d.pop("id"))

        secret = d.pop("secret")

        url = d.pop("url")

        schema = d.pop("$schema", UNSET)

        _created_by = d.pop("created_by", UNSET)
        created_by: AuthorRef | Unset
        if isinstance(_created_by, Unset):
            created_by = UNSET
        else:
            created_by = AuthorRef.from_dict(_created_by)

        _last_delivery = d.pop("last_delivery", UNSET)
        last_delivery: WebhookDelivery | Unset
        if isinstance(_last_delivery, Unset):
            last_delivery = UNSET
        else:
            last_delivery = WebhookDelivery.from_dict(_last_delivery)

        webhook_secret_output_body = cls(
            active=active,
            created_at=created_at,
            events=events,
            failures=failures,
            id=id,
            secret=secret,
            url=url,
            schema=schema,
            created_by=created_by,
            last_delivery=last_delivery,
        )

        return webhook_secret_output_body
