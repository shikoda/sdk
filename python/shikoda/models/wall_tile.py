from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.wall_screen import WallScreen


T = TypeVar("T", bound="WallTile")


@_attrs_define
class WallTile:
    """
    Attributes:
        h (int):
        screen_id (str):
        w (int):
        x (int):
        y (int):
        screen (WallScreen | Unset):
    """

    h: int
    screen_id: str
    w: int
    x: int
    y: int
    screen: WallScreen | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        h = self.h

        screen_id = self.screen_id

        w = self.w

        x = self.x

        y = self.y

        screen: dict[str, Any] | Unset = UNSET
        if not isinstance(self.screen, Unset):
            screen = self.screen.to_dict()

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
        if screen is not UNSET:
            field_dict["screen"] = screen

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.wall_screen import WallScreen  # noqa: PLC0415

        d = dict(src_dict)
        h = d.pop("h")

        screen_id = d.pop("screen_id")

        w = d.pop("w")

        x = d.pop("x")

        y = d.pop("y")

        _screen = d.pop("screen", UNSET)
        screen: WallScreen | Unset
        if isinstance(_screen, Unset):
            screen = UNSET
        else:
            screen = WallScreen.from_dict(_screen)

        wall_tile = cls(
            h=h,
            screen_id=screen_id,
            w=w,
            x=x,
            y=y,
            screen=screen,
        )

        return wall_tile
