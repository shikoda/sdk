from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="Tile")


@_attrs_define
class Tile:
    """
    Attributes:
        h (int):
        screen_id (str):
        w (int):
        x (int):
        y (int):
    """

    h: int
    screen_id: str
    w: int
    x: int
    y: int

    def to_dict(self) -> dict[str, Any]:
        h = self.h

        screen_id = self.screen_id

        w = self.w

        x = self.x

        y = self.y

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "h": h,
                "screen_id": screen_id,
                "w": w,
                "x": x,
                "y": y,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        h = d.pop("h")

        screen_id = d.pop("screen_id")

        w = d.pop("w")

        x = d.pop("x")

        y = d.pop("y")

        tile = cls(
            h=h,
            screen_id=screen_id,
            w=w,
            x=x,
            y=y,
        )

        return tile
