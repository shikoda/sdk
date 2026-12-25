from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.screenshot_output_body_shows import ScreenshotOutputBodyShows
from ..types import UNSET, Unset

T = TypeVar("T", bound="ScreenshotOutputBody")


@_attrs_define
class ScreenshotOutputBody:
    """
    Attributes:
        shows (ScreenshotOutputBodyShows): display: the whole display, other apps and inputs too; player: only the
            player's own window
        taken_at (datetime.datetime):
        url (str): The JPEG, for an hour
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    shows: ScreenshotOutputBodyShows
    taken_at: datetime.datetime
    url: str
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        shows = self.shows.value

        taken_at = self.taken_at.isoformat()

        url = self.url

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "shows": shows,
                "taken_at": taken_at,
                "url": url,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        shows = ScreenshotOutputBodyShows(d.pop("shows"))

        taken_at = datetime.datetime.fromisoformat(d.pop("taken_at"))

        url = d.pop("url")

        schema = d.pop("$schema", UNSET)

        screenshot_output_body = cls(
            shows=shows,
            taken_at=taken_at,
            url=url,
            schema=schema,
        )

        return screenshot_output_body
