from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.brand_logo import BrandLogo
    from ..models.color import Color


T = TypeVar("T", bound="BrandKit")


@_attrs_define
class BrandKit:
    """
    Attributes:
        body_font (str):
        colors (list[Color] | None):
        created_at (datetime.datetime):
        enforce (bool): The designs linked to it keep to its fonts and colours, except for people with brand.manage
        fonts (list[str] | None): The organization's font families it includes, besides its heading and body fonts
        heading_font (str): A built-in font's id or one of the organization's families; "" for none
        id (UUID):
        logos (list[BrandLogo] | None): Library images; one that was deleted is left out
        name (str):
        updated_at (datetime.datetime):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    body_font: str
    colors: list[Color] | None
    created_at: datetime.datetime
    enforce: bool
    fonts: list[str] | None
    heading_font: str
    id: UUID
    logos: list[BrandLogo] | None
    name: str
    updated_at: datetime.datetime
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        body_font = self.body_font

        colors: list[dict[str, Any]] | None
        if isinstance(self.colors, list):
            colors = []
            for colors_type_0_item_data in self.colors:
                colors_type_0_item = colors_type_0_item_data.to_dict()
                colors.append(colors_type_0_item)

        else:
            colors = self.colors

        created_at = self.created_at.isoformat()

        enforce = self.enforce

        fonts: list[str] | None
        if isinstance(self.fonts, list):
            fonts = self.fonts

        else:
            fonts = self.fonts

        heading_font = self.heading_font

        id = str(self.id)

        logos: list[dict[str, Any]] | None
        if isinstance(self.logos, list):
            logos = []
            for logos_type_0_item_data in self.logos:
                logos_type_0_item = logos_type_0_item_data.to_dict()
                logos.append(logos_type_0_item)

        else:
            logos = self.logos

        name = self.name

        updated_at = self.updated_at.isoformat()

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "body_font": body_font,
                "colors": colors,
                "created_at": created_at,
                "enforce": enforce,
                "fonts": fonts,
                "heading_font": heading_font,
                "id": id,
                "logos": logos,
                "name": name,
                "updated_at": updated_at,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.brand_logo import BrandLogo  # noqa: PLC0415
        from ..models.color import Color  # noqa: PLC0415

        d = dict(src_dict)
        body_font = d.pop("body_font")

        def _parse_colors(data: object) -> list[Color] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                colors_type_0 = []
                _colors_type_0 = data
                for colors_type_0_item_data in _colors_type_0:
                    colors_type_0_item = Color.from_dict(colors_type_0_item_data)

                    colors_type_0.append(colors_type_0_item)

                return colors_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[Color] | None, data)

        colors = _parse_colors(d.pop("colors"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        enforce = d.pop("enforce")

        def _parse_fonts(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                fonts_type_0 = cast(list[str], data)

                return fonts_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        fonts = _parse_fonts(d.pop("fonts"))

        heading_font = d.pop("heading_font")

        id = UUID(d.pop("id"))

        def _parse_logos(data: object) -> list[BrandLogo] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                logos_type_0 = []
                _logos_type_0 = data
                for logos_type_0_item_data in _logos_type_0:
                    logos_type_0_item = BrandLogo.from_dict(logos_type_0_item_data)

                    logos_type_0.append(logos_type_0_item)

                return logos_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[BrandLogo] | None, data)

        logos = _parse_logos(d.pop("logos"))

        name = d.pop("name")

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        schema = d.pop("$schema", UNSET)

        brand_kit = cls(
            body_font=body_font,
            colors=colors,
            created_at=created_at,
            enforce=enforce,
            fonts=fonts,
            heading_font=heading_font,
            id=id,
            logos=logos,
            name=name,
            updated_at=updated_at,
            schema=schema,
        )

        return brand_kit
