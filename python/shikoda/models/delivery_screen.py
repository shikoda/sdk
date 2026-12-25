from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="DeliveryScreen")


@_attrs_define
class DeliveryScreen:
    """
    Attributes:
        display_off (int): Minutes the player ran but the display was off
        id (str):
        name (str):
        offline (int): Minutes the player sent nothing for: offline, switched off or not running
        other (int): Minutes the screen showed something else: still downloading it, or a player that can't play it
        planned (int): Minutes it should have been on screen
        played (int): Minutes the screen said it showed it, display not off
        location_id (str | Unset):
    """

    display_off: int
    id: str
    name: str
    offline: int
    other: int
    planned: int
    played: int
    location_id: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        display_off = self.display_off

        id = self.id

        name = self.name

        offline = self.offline

        other = self.other

        planned = self.planned

        played = self.played

        location_id = self.location_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "display_off": display_off,
                "id": id,
                "name": name,
                "offline": offline,
                "other": other,
                "planned": planned,
                "played": played,
            }
        )
        if location_id is not UNSET:
            field_dict["location_id"] = location_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        display_off = d.pop("display_off")

        id = d.pop("id")

        name = d.pop("name")

        offline = d.pop("offline")

        other = d.pop("other")

        planned = d.pop("planned")

        played = d.pop("played")

        location_id = d.pop("location_id", UNSET)

        delivery_screen = cls(
            display_off=display_off,
            id=id,
            name=name,
            offline=offline,
            other=other,
            planned=planned,
            played=played,
            location_id=location_id,
        )

        return delivery_screen
