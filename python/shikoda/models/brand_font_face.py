from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="BrandFontFace")


@_attrs_define
class BrandFontFace:
    """
    Attributes:
        bytes_ (int):
        content_id (UUID):
        name (str):
        url (str): The font file
        weight (int):
        italic (bool | Unset):
        style (str | Unset):
        weight_max (int | Unset): A variable font: it covers weight to weight_max
    """

    bytes_: int
    content_id: UUID
    name: str
    url: str
    weight: int
    italic: bool | Unset = UNSET
    style: str | Unset = UNSET
    weight_max: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        bytes_ = self.bytes_

        content_id = str(self.content_id)

        name = self.name

        url = self.url

        weight = self.weight

        italic = self.italic

        style = self.style

        weight_max = self.weight_max

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "bytes": bytes_,
                "content_id": content_id,
                "name": name,
                "url": url,
                "weight": weight,
            }
        )
        if italic is not UNSET:
            field_dict["italic"] = italic
        if style is not UNSET:
            field_dict["style"] = style
        if weight_max is not UNSET:
            field_dict["weight_max"] = weight_max

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        bytes_ = d.pop("bytes")

        content_id = UUID(d.pop("content_id"))

        name = d.pop("name")

        url = d.pop("url")

        weight = d.pop("weight")

        italic = d.pop("italic", UNSET)

        style = d.pop("style", UNSET)

        weight_max = d.pop("weight_max", UNSET)

        brand_font_face = cls(
            bytes_=bytes_,
            content_id=content_id,
            name=name,
            url=url,
            weight=weight,
            italic=italic,
            style=style,
            weight_max=weight_max,
        )

        return brand_font_face
