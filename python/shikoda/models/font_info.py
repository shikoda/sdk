from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="FontInfo")


@_attrs_define
class FontInfo:
    """
    Attributes:
        family (str):
        format_ (str):
        weight (int):
        italic (bool | Unset):
        style (str | Unset):
        weight_max (int | Unset):
    """

    family: str
    format_: str
    weight: int
    italic: bool | Unset = UNSET
    style: str | Unset = UNSET
    weight_max: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        family = self.family

        format_ = self.format_

        weight = self.weight

        italic = self.italic

        style = self.style

        weight_max = self.weight_max

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "family": family,
                "format": format_,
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
        family = d.pop("family")

        format_ = d.pop("format")

        weight = d.pop("weight")

        italic = d.pop("italic", UNSET)

        style = d.pop("style", UNSET)

        weight_max = d.pop("weight_max", UNSET)

        font_info = cls(
            family=family,
            format_=format_,
            weight=weight,
            italic=italic,
            style=style,
            weight_max=weight_max,
        )

        return font_info
