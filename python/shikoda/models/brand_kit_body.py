from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.brand_color import BrandColor


T = TypeVar("T", bound="BrandKitBody")


@_attrs_define
class BrandKitBody:
    """
    Attributes:
        schema (str | Unset): A URL to the JSON Schema for this object.
        body_font (str | Unset):
        colors (list[BrandColor] | Unset):
        enforce (bool | Unset):
        fonts (list[str] | Unset): The organization's font families it includes, besides its heading and body fonts
        heading_font (str | Unset): A built-in font (geist, inter, montserrat, playfair, bebas, mono) or one of the
            organization's font families; "" for none
        logos (list[str] | Unset): Library images' ids, in order
        name (str | Unset):
    """

    schema: str | Unset = UNSET
    body_font: str | Unset = UNSET
    colors: list[BrandColor] | Unset = UNSET
    enforce: bool | Unset = UNSET
    fonts: list[str] | Unset = UNSET
    heading_font: str | Unset = UNSET
    logos: list[str] | Unset = UNSET
    name: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        schema = self.schema

        body_font = self.body_font

        colors: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.colors, Unset):
            colors = []
            for colors_item_data in self.colors:
                colors_item = colors_item_data.to_dict()
                colors.append(colors_item)

        enforce = self.enforce

        fonts: list[str] | Unset = UNSET
        if not isinstance(self.fonts, Unset):
            fonts = self.fonts

        heading_font = self.heading_font

        logos: list[str] | Unset = UNSET
        if not isinstance(self.logos, Unset):
            logos = self.logos

        name = self.name

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if body_font is not UNSET:
            field_dict["body_font"] = body_font
        if colors is not UNSET:
            field_dict["colors"] = colors
        if enforce is not UNSET:
            field_dict["enforce"] = enforce
        if fonts is not UNSET:
            field_dict["fonts"] = fonts
        if heading_font is not UNSET:
            field_dict["heading_font"] = heading_font
        if logos is not UNSET:
            field_dict["logos"] = logos
        if name is not UNSET:
            field_dict["name"] = name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.brand_color import BrandColor  # noqa: PLC0415

        d = dict(src_dict)
        schema = d.pop("$schema", UNSET)

        body_font = d.pop("body_font", UNSET)

        _colors = d.pop("colors", UNSET)
        colors: list[BrandColor] | Unset = UNSET
        if _colors is not UNSET:
            colors = []
            for colors_item_data in _colors:
                colors_item = BrandColor.from_dict(colors_item_data)

                colors.append(colors_item)

        enforce = d.pop("enforce", UNSET)

        fonts = cast(list[str], d.pop("fonts", UNSET))

        heading_font = d.pop("heading_font", UNSET)

        logos = cast(list[str], d.pop("logos", UNSET))

        name = d.pop("name", UNSET)

        brand_kit_body = cls(
            schema=schema,
            body_font=body_font,
            colors=colors,
            enforce=enforce,
            fonts=fonts,
            heading_font=heading_font,
            logos=logos,
            name=name,
        )

        return brand_kit_body
