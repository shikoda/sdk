from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..models.stock_photo_kind import StockPhotoKind
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.origin import Origin


T = TypeVar("T", bound="StockPhoto")


@_attrs_define
class StockPhoto:
    """
    Attributes:
        id (str):
        kind (StockPhotoKind):
        origin (Origin):
        preview_url (str):
        thumbnail_url (str):
        content_id (UUID | Unset): Already in the library as this item
        description (str | Unset):
        duration_ms (int | Unset):
        height (int | Unset):
        preview_video_url (str | Unset):
        tags (list[str] | None | Unset):
        title (str | Unset):
        width (int | Unset):
    """

    id: str
    kind: StockPhotoKind
    origin: Origin
    preview_url: str
    thumbnail_url: str
    content_id: UUID | Unset = UNSET
    description: str | Unset = UNSET
    duration_ms: int | Unset = UNSET
    height: int | Unset = UNSET
    preview_video_url: str | Unset = UNSET
    tags: list[str] | None | Unset = UNSET
    title: str | Unset = UNSET
    width: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        kind = self.kind.value

        origin = self.origin.to_dict()

        preview_url = self.preview_url

        thumbnail_url = self.thumbnail_url

        content_id: str | Unset = UNSET
        if not isinstance(self.content_id, Unset):
            content_id = str(self.content_id)

        description = self.description

        duration_ms = self.duration_ms

        height = self.height

        preview_video_url = self.preview_video_url

        tags: list[str] | None | Unset
        if isinstance(self.tags, Unset):
            tags = UNSET
        elif isinstance(self.tags, list):
            tags = self.tags

        else:
            tags = self.tags

        title = self.title

        width = self.width

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "kind": kind,
                "origin": origin,
                "preview_url": preview_url,
                "thumbnail_url": thumbnail_url,
            }
        )
        if content_id is not UNSET:
            field_dict["content_id"] = content_id
        if description is not UNSET:
            field_dict["description"] = description
        if duration_ms is not UNSET:
            field_dict["duration_ms"] = duration_ms
        if height is not UNSET:
            field_dict["height"] = height
        if preview_video_url is not UNSET:
            field_dict["preview_video_url"] = preview_video_url
        if tags is not UNSET:
            field_dict["tags"] = tags
        if title is not UNSET:
            field_dict["title"] = title
        if width is not UNSET:
            field_dict["width"] = width

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.origin import Origin  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        kind = StockPhotoKind(d.pop("kind"))

        origin = Origin.from_dict(d.pop("origin"))

        preview_url = d.pop("preview_url")

        thumbnail_url = d.pop("thumbnail_url")

        _content_id = d.pop("content_id", UNSET)
        content_id: UUID | Unset
        if isinstance(_content_id, Unset):
            content_id = UNSET
        else:
            content_id = UUID(_content_id)

        description = d.pop("description", UNSET)

        duration_ms = d.pop("duration_ms", UNSET)

        height = d.pop("height", UNSET)

        preview_video_url = d.pop("preview_video_url", UNSET)

        def _parse_tags(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                tags_type_0 = cast(list[str], data)

                return tags_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        tags = _parse_tags(d.pop("tags", UNSET))

        title = d.pop("title", UNSET)

        width = d.pop("width", UNSET)

        stock_photo = cls(
            id=id,
            kind=kind,
            origin=origin,
            preview_url=preview_url,
            thumbnail_url=thumbnail_url,
            content_id=content_id,
            description=description,
            duration_ms=duration_ms,
            height=height,
            preview_video_url=preview_video_url,
            tags=tags,
            title=title,
            width=width,
        )

        return stock_photo
