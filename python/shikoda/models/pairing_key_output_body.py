from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.screen import Screen


T = TypeVar("T", bound="PairingKeyOutputBody")


@_attrs_define
class PairingKeyOutputBody:
    """
    Attributes:
        screen (Screen):
        schema (str | Unset): A URL to the JSON Schema for this object.
        pairing_key (str | Unset): Shown only now; type it on the player. Absent when the screen was made from a
            player's pairing code
        pairing_key_expires_at (datetime.datetime | Unset):
    """

    screen: Screen
    schema: str | Unset = UNSET
    pairing_key: str | Unset = UNSET
    pairing_key_expires_at: datetime.datetime | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        screen = self.screen.to_dict()

        schema = self.schema

        pairing_key = self.pairing_key

        pairing_key_expires_at: str | Unset = UNSET
        if not isinstance(self.pairing_key_expires_at, Unset):
            pairing_key_expires_at = self.pairing_key_expires_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "screen": screen,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if pairing_key is not UNSET:
            field_dict["pairing_key"] = pairing_key
        if pairing_key_expires_at is not UNSET:
            field_dict["pairing_key_expires_at"] = pairing_key_expires_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.screen import Screen  # noqa: PLC0415

        d = dict(src_dict)
        screen = Screen.from_dict(d.pop("screen"))

        schema = d.pop("$schema", UNSET)

        pairing_key = d.pop("pairing_key", UNSET)

        _pairing_key_expires_at = d.pop("pairing_key_expires_at", UNSET)
        pairing_key_expires_at: datetime.datetime | Unset
        if isinstance(_pairing_key_expires_at, Unset):
            pairing_key_expires_at = UNSET
        else:
            pairing_key_expires_at = datetime.datetime.fromisoformat(_pairing_key_expires_at)

        pairing_key_output_body = cls(
            screen=screen,
            schema=schema,
            pairing_key=pairing_key,
            pairing_key_expires_at=pairing_key_expires_at,
        )

        return pairing_key_output_body
