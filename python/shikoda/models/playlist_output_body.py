from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="PlaylistOutputBody")


@_attrs_define
class PlaylistOutputBody:
    """
    Attributes:
        etag (str): What the screen sees as the playlist's ETag
        playlist (Any): In the player's playlist schema
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    etag: str
    playlist: Any
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        etag = self.etag

        playlist = self.playlist

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "etag": etag,
                "playlist": playlist,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        etag = d.pop("etag")

        playlist = d.pop("playlist")

        schema = d.pop("$schema", UNSET)

        playlist_output_body = cls(
            etag=etag,
            playlist=playlist,
            schema=schema,
        )

        return playlist_output_body
