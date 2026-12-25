from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.hub import Hub


T = TypeVar("T", bound="HubKeyOutputBody")


@_attrs_define
class HubKeyOutputBody:
    """
    Attributes:
        hub (Hub):
        pairing_key (str): Shown only now
        pairing_key_expires_at (datetime.datetime):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    hub: Hub
    pairing_key: str
    pairing_key_expires_at: datetime.datetime
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        hub = self.hub.to_dict()

        pairing_key = self.pairing_key

        pairing_key_expires_at = self.pairing_key_expires_at.isoformat()

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "hub": hub,
                "pairing_key": pairing_key,
                "pairing_key_expires_at": pairing_key_expires_at,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.hub import Hub  # noqa: PLC0415

        d = dict(src_dict)
        hub = Hub.from_dict(d.pop("hub"))

        pairing_key = d.pop("pairing_key")

        pairing_key_expires_at = datetime.datetime.fromisoformat(d.pop("pairing_key_expires_at"))

        schema = d.pop("$schema", UNSET)

        hub_key_output_body = cls(
            hub=hub,
            pairing_key=pairing_key,
            pairing_key_expires_at=pairing_key_expires_at,
            schema=schema,
        )

        return hub_key_output_body
