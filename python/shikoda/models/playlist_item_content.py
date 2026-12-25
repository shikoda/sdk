from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.playlist_item_content_kind import PlaylistItemContentKind
from ..models.playlist_item_content_status import PlaylistItemContentStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="PlaylistItemContent")


@_attrs_define
class PlaylistItemContent:
    """
    Attributes:
        id (UUID):
        kind (PlaylistItemContentKind):
        name (str):
        status (PlaylistItemContentStatus):
        duration_ms (int | Unset): A video's length
        pages (int | Unset): A document's pages: the item's duration is each page's
        thumbnail_url (str | Unset):
    """

    id: UUID
    kind: PlaylistItemContentKind
    name: str
    status: PlaylistItemContentStatus
    duration_ms: int | Unset = UNSET
    pages: int | Unset = UNSET
    thumbnail_url: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        kind = self.kind.value

        name = self.name

        status = self.status.value

        duration_ms = self.duration_ms

        pages = self.pages

        thumbnail_url = self.thumbnail_url

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "kind": kind,
                "name": name,
                "status": status,
            }
        )
        if duration_ms is not UNSET:
            field_dict["duration_ms"] = duration_ms
        if pages is not UNSET:
            field_dict["pages"] = pages
        if thumbnail_url is not UNSET:
            field_dict["thumbnail_url"] = thumbnail_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        kind = PlaylistItemContentKind(d.pop("kind"))

        name = d.pop("name")

        status = PlaylistItemContentStatus(d.pop("status"))

        duration_ms = d.pop("duration_ms", UNSET)

        pages = d.pop("pages", UNSET)

        thumbnail_url = d.pop("thumbnail_url", UNSET)

        playlist_item_content = cls(
            id=id,
            kind=kind,
            name=name,
            status=status,
            duration_ms=duration_ms,
            pages=pages,
            thumbnail_url=thumbnail_url,
        )

        return playlist_item_content
