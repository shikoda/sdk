from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateWebhookInputBody")


@_attrs_define
class UpdateWebhookInputBody:
    """
    Attributes:
        schema (str | Unset): A URL to the JSON Schema for this object.
        active (bool | Unset):
        events (list[str] | Unset): Replaces them; empty: all of them
        url (str | Unset):
    """

    schema: str | Unset = UNSET
    active: bool | Unset = UNSET
    events: list[str] | Unset = UNSET
    url: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        schema = self.schema

        active = self.active

        events: list[str] | Unset = UNSET
        if not isinstance(self.events, Unset):
            events = self.events

        url = self.url

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if active is not UNSET:
            field_dict["active"] = active
        if events is not UNSET:
            field_dict["events"] = events
        if url is not UNSET:
            field_dict["url"] = url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        schema = d.pop("$schema", UNSET)

        active = d.pop("active", UNSET)

        events = cast(list[str], d.pop("events", UNSET))

        url = d.pop("url", UNSET)

        update_webhook_input_body = cls(
            schema=schema,
            active=active,
            events=events,
            url=url,
        )

        return update_webhook_input_body
