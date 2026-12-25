from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="BrandLogo")


@_attrs_define
class BrandLogo:
    """
    Attributes:
        id (UUID):
        name (str):
        height (int | Unset):
        thumbnail_url (str | Unset):
        url (str | Unset):
        width (int | Unset):
    """

    id: UUID
    name: str
    height: int | Unset = UNSET
    thumbnail_url: str | Unset = UNSET
    url: str | Unset = UNSET
    width: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        name = self.name

        height = self.height

        thumbnail_url = self.thumbnail_url

        url = self.url

        width = self.width

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "name": name,
            }
        )
        if height is not UNSET:
            field_dict["height"] = height
        if thumbnail_url is not UNSET:
            field_dict["thumbnail_url"] = thumbnail_url
        if url is not UNSET:
            field_dict["url"] = url
        if width is not UNSET:
            field_dict["width"] = width

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        name = d.pop("name")

        height = d.pop("height", UNSET)

        thumbnail_url = d.pop("thumbnail_url", UNSET)

        url = d.pop("url", UNSET)

        width = d.pop("width", UNSET)

        brand_logo = cls(
            id=id,
            name=name,
            height=height,
            thumbnail_url=thumbnail_url,
            url=url,
            width=width,
        )

        return brand_logo
