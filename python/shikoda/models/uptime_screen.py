from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="UptimeScreen")


@_attrs_define
class UptimeScreen:
    """
    Attributes:
        display_off (int): Minutes the display was off, where the player can tell
        display_on (int): Minutes the display was on, where the player can tell
        id (str):
        minutes (int): Minutes that count: from the screen's first report (or from) to to, or 5 minutes ago
        name (str):
        reporting (bool): Its player has reported (from its first report on, minutes count)
        up (int): Minutes the player was running
        last_seen_at (datetime.datetime | Unset):
        location_id (str | Unset):
        since (datetime.datetime | Unset): The hour of its first report
    """

    display_off: int
    display_on: int
    id: str
    minutes: int
    name: str
    reporting: bool
    up: int
    last_seen_at: datetime.datetime | Unset = UNSET
    location_id: str | Unset = UNSET
    since: datetime.datetime | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        display_off = self.display_off

        display_on = self.display_on

        id = self.id

        minutes = self.minutes

        name = self.name

        reporting = self.reporting

        up = self.up

        last_seen_at: str | Unset = UNSET
        if not isinstance(self.last_seen_at, Unset):
            last_seen_at = self.last_seen_at.isoformat()

        location_id = self.location_id

        since: str | Unset = UNSET
        if not isinstance(self.since, Unset):
            since = self.since.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "display_off": display_off,
                "display_on": display_on,
                "id": id,
                "minutes": minutes,
                "name": name,
                "reporting": reporting,
                "up": up,
            }
        )
        if last_seen_at is not UNSET:
            field_dict["last_seen_at"] = last_seen_at
        if location_id is not UNSET:
            field_dict["location_id"] = location_id
        if since is not UNSET:
            field_dict["since"] = since

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        display_off = d.pop("display_off")

        display_on = d.pop("display_on")

        id = d.pop("id")

        minutes = d.pop("minutes")

        name = d.pop("name")

        reporting = d.pop("reporting")

        up = d.pop("up")

        _last_seen_at = d.pop("last_seen_at", UNSET)
        last_seen_at: datetime.datetime | Unset
        if isinstance(_last_seen_at, Unset):
            last_seen_at = UNSET
        else:
            last_seen_at = datetime.datetime.fromisoformat(_last_seen_at)

        location_id = d.pop("location_id", UNSET)

        _since = d.pop("since", UNSET)
        since: datetime.datetime | Unset
        if isinstance(_since, Unset):
            since = UNSET
        else:
            since = datetime.datetime.fromisoformat(_since)

        uptime_screen = cls(
            display_off=display_off,
            display_on=display_on,
            id=id,
            minutes=minutes,
            name=name,
            reporting=reporting,
            up=up,
            last_seen_at=last_seen_at,
            location_id=location_id,
            since=since,
        )

        return uptime_screen
