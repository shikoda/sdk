from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.slot_content import SlotContent
    from ..models.slot_playlist import SlotPlaylist


T = TypeVar("T", bound="ScheduleSlot")


@_attrs_define
class ScheduleSlot:
    """
    Attributes:
        color (str | Unset): #rrggbb, how the app draws it; unique within the schedule
        content (SlotContent | Unset):
        content_id (str | Unset): What it shows: a design, or playlist_id
        content_version (int | Unset): The design's version when saved; set by the API
        days (list[int] | None | Unset): 0 = Sunday … 6 = Saturday; none: every day
        end (str | Unset): HH:MM, excluded; before start wraps past midnight; none: until midnight
        from_ (str | Unset): YYYY-MM-DD: from this date
        playlist (SlotPlaylist | Unset):
        playlist_id (str | Unset): What it shows: a playlist, or content_id
        playlist_version (int | Unset): The playlist's version when saved; set by the API
        start (str | Unset): HH:MM; none: from midnight
        to (str | Unset): YYYY-MM-DD, included: until this date
    """

    color: str | Unset = UNSET
    content: SlotContent | Unset = UNSET
    content_id: str | Unset = UNSET
    content_version: int | Unset = UNSET
    days: list[int] | None | Unset = UNSET
    end: str | Unset = UNSET
    from_: str | Unset = UNSET
    playlist: SlotPlaylist | Unset = UNSET
    playlist_id: str | Unset = UNSET
    playlist_version: int | Unset = UNSET
    start: str | Unset = UNSET
    to: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        color = self.color

        content: dict[str, Any] | Unset = UNSET
        if not isinstance(self.content, Unset):
            content = self.content.to_dict()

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

        playlist: dict[str, Any] | Unset = UNSET
        if not isinstance(self.playlist, Unset):
            playlist = self.playlist.to_dict()

        playlist_id = self.playlist_id

        playlist_version = self.playlist_version

        start = self.start

        to = self.to

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if color is not UNSET:
            field_dict["color"] = color
        if content is not UNSET:
            field_dict["content"] = content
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
        if playlist is not UNSET:
            field_dict["playlist"] = playlist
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
        from ..models.slot_content import SlotContent  # noqa: PLC0415
        from ..models.slot_playlist import SlotPlaylist  # noqa: PLC0415

        d = dict(src_dict)
        color = d.pop("color", UNSET)

        _content = d.pop("content", UNSET)
        content: SlotContent | Unset
        if isinstance(_content, Unset):
            content = UNSET
        else:
            content = SlotContent.from_dict(_content)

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

        _playlist = d.pop("playlist", UNSET)
        playlist: SlotPlaylist | Unset
        if isinstance(_playlist, Unset):
            playlist = UNSET
        else:
            playlist = SlotPlaylist.from_dict(_playlist)

        playlist_id = d.pop("playlist_id", UNSET)

        playlist_version = d.pop("playlist_version", UNSET)

        start = d.pop("start", UNSET)

        to = d.pop("to", UNSET)

        schedule_slot = cls(
            color=color,
            content=content,
            content_id=content_id,
            content_version=content_version,
            days=days,
            end=end,
            from_=from_,
            playlist=playlist,
            playlist_id=playlist_id,
            playlist_version=playlist_version,
            start=start,
            to=to,
        )

        return schedule_slot
