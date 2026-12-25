from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.slot_playlist_kind import SlotPlaylistKind

T = TypeVar("T", bound="SlotPlaylist")


@_attrs_define
class SlotPlaylist:
    """
    Attributes:
        id (str):
        kind (SlotPlaylistKind):
        latest_version (int): Its latest version; the slot plays playlist_version
        name (str):
    """

    id: str
    kind: SlotPlaylistKind
    latest_version: int
    name: str

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        kind = self.kind.value

        latest_version = self.latest_version

        name = self.name

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "kind": kind,
                "latest_version": latest_version,
                "name": name,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        kind = SlotPlaylistKind(d.pop("kind"))

        latest_version = d.pop("latest_version")

        name = d.pop("name")

        slot_playlist = cls(
            id=id,
            kind=kind,
            latest_version=latest_version,
            name=name,
        )

        return slot_playlist
