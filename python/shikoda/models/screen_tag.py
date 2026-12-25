from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="ScreenTag")


@_attrs_define
class ScreenTag:
    """
    Attributes:
        screens (int):
        tag (str):
    """

    screens: int
    tag: str

    def to_dict(self) -> dict[str, Any]:
        screens = self.screens

        tag = self.tag

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "screens": screens,
                "tag": tag,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        screens = d.pop("screens")

        tag = d.pop("tag")

        screen_tag = cls(
            screens=screens,
            tag=tag,
        )

        return screen_tag
