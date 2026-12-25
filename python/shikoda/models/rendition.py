from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.rendition_name import RenditionName
from ..types import UNSET, Unset

T = TypeVar("T", bound="Rendition")


@_attrs_define
class Rendition:
    """
    Attributes:
        content_type (str):
        name (RenditionName): untrimmed: a trimmed video's whole length, for trimming it again; display: what screens
            play; poster: a video's still; thumbnail: for grids; storyboard: a video's frames tiled in one image, for
            scrubbing; file: a Rive file as uploaded; page: a document's page as screens play it (see page)
        size (int):
        url (str): Immutable: cache it forever
        columns (int | Unset): Storyboard: frames per row; a frame is width/columns wide
        duration_ms (int | Unset): An untrimmed's length
        frames (int | Unset): Storyboard: how many frames, evenly spread across the video, left to right then top to
            bottom
        height (int | Unset):
        page (int | Unset): A document's page: which, from 1
        width (int | Unset):
    """

    content_type: str
    name: RenditionName
    size: int
    url: str
    columns: int | Unset = UNSET
    duration_ms: int | Unset = UNSET
    frames: int | Unset = UNSET
    height: int | Unset = UNSET
    page: int | Unset = UNSET
    width: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        content_type = self.content_type

        name = self.name.value

        size = self.size

        url = self.url

        columns = self.columns

        duration_ms = self.duration_ms

        frames = self.frames

        height = self.height

        page = self.page

        width = self.width

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "content_type": content_type,
                "name": name,
                "size": size,
                "url": url,
            }
        )
        if columns is not UNSET:
            field_dict["columns"] = columns
        if duration_ms is not UNSET:
            field_dict["duration_ms"] = duration_ms
        if frames is not UNSET:
            field_dict["frames"] = frames
        if height is not UNSET:
            field_dict["height"] = height
        if page is not UNSET:
            field_dict["page"] = page
        if width is not UNSET:
            field_dict["width"] = width

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        content_type = d.pop("content_type")

        name = RenditionName(d.pop("name"))

        size = d.pop("size")

        url = d.pop("url")

        columns = d.pop("columns", UNSET)

        duration_ms = d.pop("duration_ms", UNSET)

        frames = d.pop("frames", UNSET)

        height = d.pop("height", UNSET)

        page = d.pop("page", UNSET)

        width = d.pop("width", UNSET)

        rendition = cls(
            content_type=content_type,
            name=name,
            size=size,
            url=url,
            columns=columns,
            duration_ms=duration_ms,
            frames=frames,
            height=height,
            page=page,
            width=width,
        )

        return rendition
