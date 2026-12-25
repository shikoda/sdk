from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="UptimeLocation")


@_attrs_define
class UptimeLocation:
    """
    Attributes:
        display_off (int): Minutes the display was off, where the player can tell
        display_on (int): Minutes the display was on, where the player can tell
        id (str): Empty: screens without a location
        minutes (int): Minutes that count: from the screen's first report (or from) to to, or 5 minutes ago
        name (str):
        screens (int): Screens reporting
        up (int): Minutes the player was running
    """

    display_off: int
    display_on: int
    id: str
    minutes: int
    name: str
    screens: int
    up: int

    def to_dict(self) -> dict[str, Any]:
        display_off = self.display_off

        display_on = self.display_on

        id = self.id

        minutes = self.minutes

        name = self.name

        screens = self.screens

        up = self.up

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "display_off": display_off,
                "display_on": display_on,
                "id": id,
                "minutes": minutes,
                "name": name,
                "screens": screens,
                "up": up,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        display_off = d.pop("display_off")

        display_on = d.pop("display_on")

        id = d.pop("id")

        minutes = d.pop("minutes")

        name = d.pop("name")

        screens = d.pop("screens")

        up = d.pop("up")

        uptime_location = cls(
            display_off=display_off,
            display_on=display_on,
            id=id,
            minutes=minutes,
            name=name,
            screens=screens,
            up=up,
        )

        return uptime_location
