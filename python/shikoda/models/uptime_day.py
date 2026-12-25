from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="UptimeDay")


@_attrs_define
class UptimeDay:
    """
    Attributes:
        day (str): YYYY-MM-DD in tz
        display_off (int): Minutes the display was off, where the player can tell
        display_on (int): Minutes the display was on, where the player can tell
        minutes (int): Minutes that count: from the screen's first report (or from) to to, or 5 minutes ago
        up (int): Minutes the player was running
    """

    day: str
    display_off: int
    display_on: int
    minutes: int
    up: int

    def to_dict(self) -> dict[str, Any]:
        day = self.day

        display_off = self.display_off

        display_on = self.display_on

        minutes = self.minutes

        up = self.up

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "day": day,
                "display_off": display_off,
                "display_on": display_on,
                "minutes": minutes,
                "up": up,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        day = d.pop("day")

        display_off = d.pop("display_off")

        display_on = d.pop("display_on")

        minutes = d.pop("minutes")

        up = d.pop("up")

        uptime_day = cls(
            day=day,
            display_off=display_off,
            display_on=display_on,
            minutes=minutes,
            up=up,
        )

        return uptime_day
