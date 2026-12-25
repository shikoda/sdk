from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="PlayRow")


@_attrs_define
class PlayRow:
    """
    Attributes:
        cut (int): Cut short
        display_off (int): heard only: minutes the display was off, where the player can tell
        display_on (int): heard only: minutes the display was on, where the player can tell
        failed (int):
        key (str): day: YYYY-MM-DD; content, screen, location: its id (empty: not known); weekday_hour: 0 (Monday)–6;
            hour_content and heard: YYYY-MM-DDTHH; total: empty
        live_minutes (int): Of those, minutes a live item showed its live link (not its saved file)
        minutes (int): Minutes on screen by the players' samples, by itself or in a design's region (heard: minutes
            sampled)
        ms (int): Time on screen, by the plays
        plays (int): Played to the end
        screens (int): Screens that played something
        key2 (str | Unset):
    """

    cut: int
    display_off: int
    display_on: int
    failed: int
    key: str
    live_minutes: int
    minutes: int
    ms: int
    plays: int
    screens: int
    key2: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        cut = self.cut

        display_off = self.display_off

        display_on = self.display_on

        failed = self.failed

        key = self.key

        live_minutes = self.live_minutes

        minutes = self.minutes

        ms = self.ms

        plays = self.plays

        screens = self.screens

        key2 = self.key2

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "cut": cut,
                "display_off": display_off,
                "display_on": display_on,
                "failed": failed,
                "key": key,
                "live_minutes": live_minutes,
                "minutes": minutes,
                "ms": ms,
                "plays": plays,
                "screens": screens,
            }
        )
        if key2 is not UNSET:
            field_dict["key2"] = key2

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        cut = d.pop("cut")

        display_off = d.pop("display_off")

        display_on = d.pop("display_on")

        failed = d.pop("failed")

        key = d.pop("key")

        live_minutes = d.pop("live_minutes")

        minutes = d.pop("minutes")

        ms = d.pop("ms")

        plays = d.pop("plays")

        screens = d.pop("screens")

        key2 = d.pop("key2", UNSET)

        play_row = cls(
            cut=cut,
            display_off=display_off,
            display_on=display_on,
            failed=failed,
            key=key,
            live_minutes=live_minutes,
            minutes=minutes,
            ms=ms,
            plays=plays,
            screens=screens,
            key2=key2,
        )

        return play_row
