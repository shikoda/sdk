from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.webhook import Webhook


T = TypeVar("T", bound="ListWebhooksOutputBody")


@_attrs_define
class ListWebhooksOutputBody:
    """
    Attributes:
        events (list[str] | None): Every event a webhook can get
        webhooks (list[Webhook] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    events: list[str] | None
    webhooks: list[Webhook] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        events: list[str] | None
        if isinstance(self.events, list):
            events = self.events

        else:
            events = self.events

        webhooks: list[dict[str, Any]] | None
        if isinstance(self.webhooks, list):
            webhooks = []
            for webhooks_type_0_item_data in self.webhooks:
                webhooks_type_0_item = webhooks_type_0_item_data.to_dict()
                webhooks.append(webhooks_type_0_item)

        else:
            webhooks = self.webhooks

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "events": events,
                "webhooks": webhooks,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.webhook import Webhook  # noqa: PLC0415

        d = dict(src_dict)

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

        def _parse_webhooks(data: object) -> list[Webhook] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                webhooks_type_0 = []
                _webhooks_type_0 = data
                for webhooks_type_0_item_data in _webhooks_type_0:
                    webhooks_type_0_item = Webhook.from_dict(webhooks_type_0_item_data)

                    webhooks_type_0.append(webhooks_type_0_item)

                return webhooks_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[Webhook] | None, data)

        webhooks = _parse_webhooks(d.pop("webhooks"))

        schema = d.pop("$schema", UNSET)

        list_webhooks_output_body = cls(
            events=events,
            webhooks=webhooks,
            schema=schema,
        )

        return list_webhooks_output_body
