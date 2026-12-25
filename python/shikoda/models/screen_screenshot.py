from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.screen_screenshot_shows import ScreenScreenshotShows

T = TypeVar("T", bound="ScreenScreenshot")


@_attrs_define
class ScreenScreenshot:
    """
    Attributes:
        screen_id (str):
        shows (ScreenScreenshotShows):
        taken_at (datetime.datetime):
        url (str): The JPEG, for an hour
    """

    screen_id: str
    shows: ScreenScreenshotShows
    taken_at: datetime.datetime
    url: str

    def to_dict(self) -> dict[str, Any]:
        screen_id = self.screen_id

        shows = self.shows.value

        taken_at = self.taken_at.isoformat()

        url = self.url

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "screen_id": screen_id,
                "shows": shows,
                "taken_at": taken_at,
                "url": url,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        screen_id = d.pop("screen_id")

        shows = ScreenScreenshotShows(d.pop("shows"))

        taken_at = datetime.datetime.fromisoformat(d.pop("taken_at"))

        url = d.pop("url")

        screen_screenshot = cls(
            screen_id=screen_id,
            shows=shows,
            taken_at=taken_at,
            url=url,
        )

        return screen_screenshot
