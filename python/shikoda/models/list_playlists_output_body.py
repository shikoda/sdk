from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.library_playlist import LibraryPlaylist


T = TypeVar("T", bound="ListPlaylistsOutputBody")


@_attrs_define
class ListPlaylistsOutputBody:
    """
    Attributes:
        playlists (list[LibraryPlaylist] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    playlists: list[LibraryPlaylist] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        playlists: list[dict[str, Any]] | None
        if isinstance(self.playlists, list):
            playlists = []
            for playlists_type_0_item_data in self.playlists:
                playlists_type_0_item = playlists_type_0_item_data.to_dict()
                playlists.append(playlists_type_0_item)

        else:
            playlists = self.playlists

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "playlists": playlists,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.library_playlist import LibraryPlaylist  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_playlists(data: object) -> list[LibraryPlaylist] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                playlists_type_0 = []
                _playlists_type_0 = data
                for playlists_type_0_item_data in _playlists_type_0:
                    playlists_type_0_item = LibraryPlaylist.from_dict(playlists_type_0_item_data)

                    playlists_type_0.append(playlists_type_0_item)

                return playlists_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[LibraryPlaylist] | None, data)

        playlists = _parse_playlists(d.pop("playlists"))

        schema = d.pop("$schema", UNSET)

        list_playlists_output_body = cls(
            playlists=playlists,
            schema=schema,
        )

        return list_playlists_output_body
