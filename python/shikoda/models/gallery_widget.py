from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="GalleryWidget")


@_attrs_define
class GalleryWidget:
    """
    Attributes:
        description (str):
        document (Any): Its widget document (the design schema's widget): page, size and settings
        id (str): shikoda/<name>: a widget layer's widgetId (widgetVersion 0)
        name (str):
        title (str): In English; the app names it in the user's language
        version (int): Rises when it changes; layers follow it by themselves
        thumbnail_url (str | Unset): A picture of it with its defaults; missing until the worker has drawn this version
    """

    description: str
    document: Any
    id: str
    name: str
    title: str
    version: int
    thumbnail_url: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        description = self.description

        document = self.document

        id = self.id

        name = self.name

        title = self.title

        version = self.version

        thumbnail_url = self.thumbnail_url

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "description": description,
                "document": document,
                "id": id,
                "name": name,
                "title": title,
                "version": version,
            }
        )
        if thumbnail_url is not UNSET:
            field_dict["thumbnail_url"] = thumbnail_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        description = d.pop("description")

        document = d.pop("document")

        id = d.pop("id")

        name = d.pop("name")

        title = d.pop("title")

        version = d.pop("version")

        thumbnail_url = d.pop("thumbnail_url", UNSET)

        gallery_widget = cls(
            description=description,
            document=document,
            id=id,
            name=name,
            title=title,
            version=version,
            thumbnail_url=thumbnail_url,
        )

        return gallery_widget
