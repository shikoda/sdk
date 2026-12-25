from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="DeliverySum")


@_attrs_define
class DeliverySum:
    """
    Attributes:
        display_off (int): Minutes the player ran but the display was off
        offline (int): Minutes the player sent nothing for: offline, switched off or not running
        other (int): Minutes the screen showed something else: still downloading it, or a player that can't play it
        planned (int): Minutes it should have been on screen
        played (int): Minutes the screen said it showed it, display not off
    """

    display_off: int
    offline: int
    other: int
    planned: int
    played: int

    def to_dict(self) -> dict[str, Any]:
        display_off = self.display_off

        offline = self.offline

        other = self.other

        planned = self.planned

        played = self.played

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "display_off": display_off,
                "offline": offline,
                "other": other,
                "planned": planned,
                "played": played,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        display_off = d.pop("display_off")

        offline = d.pop("offline")

        other = d.pop("other")

        planned = d.pop("planned")

        played = d.pop("played")

        delivery_sum = cls(
            display_off=display_off,
            offline=offline,
            other=other,
            planned=planned,
            played=played,
        )

        return delivery_sum
