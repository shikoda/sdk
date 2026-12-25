from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="Slot")


@_attrs_define
class Slot:
    """
    Attributes:
        color (str | Unset): #rrggbb, how the app draws it; unique within the schedule
        content_id (str | Unset): What it shows: a design, or playlist_id
        content_version (int | Unset): The design's version when saved; set by the API
        days (list[int] | None | Unset): 0 = Sunday … 6 = Saturday; none: every day
        end (str | Unset): HH:MM, excluded; before start wraps past midnight; none: until midnight
        from_ (str | Unset): YYYY-MM-DD: from this date
        playlist_id (str | Unset): What it shows: a playlist, or content_id
        playlist_version (int | Unset): The playlist's version when saved; set by the API
        start (str | Unset): HH:MM; none: from midnight
        to (str | Unset): YYYY-MM-DD, included: until this date
    """

    color: str | Unset = UNSET
    content_id: str | Unset = UNSET
    content_version: int | Unset = UNSET
    days: list[int] | None | Unset = UNSET
    end: str | Unset = UNSET
    from_: str | Unset = UNSET
    playlist_id: str | Unset = UNSET
    playlist_version: int | Unset = UNSET
    start: str | Unset = UNSET
    to: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        color = self.color

        content_id = self.content_id

        content_version = self.content_version

        days: list[int] | None | Unset
        if isinstance(self.days, Unset):
            days = UNSET
        elif isinstance(self.days, list):
            days = self.days

        else:
            days = self.days

        end = self.end

        from_ = self.from_

        playlist_id = self.playlist_id

        playlist_version = self.playlist_version

        start = self.start

        to = self.to

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if color is not UNSET:
            field_dict["color"] = color
        if content_id is not UNSET:
            field_dict["content_id"] = content_id
        if content_version is not UNSET:
            field_dict["content_version"] = content_version
        if days is not UNSET:
            field_dict["days"] = days
        if end is not UNSET:
            field_dict["end"] = end
        if from_ is not UNSET:
            field_dict["from"] = from_
        if playlist_id is not UNSET:
            field_dict["playlist_id"] = playlist_id
        if playlist_version is not UNSET:
            field_dict["playlist_version"] = playlist_version
        if start is not UNSET:
            field_dict["start"] = start
        if to is not UNSET:
            field_dict["to"] = to

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        color = d.pop("color", UNSET)

        content_id = d.pop("content_id", UNSET)

        content_version = d.pop("content_version", UNSET)

        def _parse_days(data: object) -> list[int] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                days_type_0 = cast(list[int], data)

                return days_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int] | None | Unset, data)

        days = _parse_days(d.pop("days", UNSET))

        end = d.pop("end", UNSET)

        from_ = d.pop("from", UNSET)

        playlist_id = d.pop("playlist_id", UNSET)

        playlist_version = d.pop("playlist_version", UNSET)

        start = d.pop("start", UNSET)

        to = d.pop("to", UNSET)

        slot = cls(
            color=color,
            content_id=content_id,
            content_version=content_version,
            days=days,
            end=end,
            from_=from_,
            playlist_id=playlist_id,
            playlist_version=playlist_version,
            start=start,
            to=to,
        )

        return slot
