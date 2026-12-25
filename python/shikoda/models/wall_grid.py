from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="WallGrid")


@_attrs_define
class WallGrid:
    """
    Attributes:
        cols (int):
        rows (int):
        tile_height (int):
        tile_width (int): A screen's width in pixels, e.g. 1920
        bezel (int | Unset): Pixels between screens, for the frames around them
    """

    cols: int
    rows: int
    tile_height: int
    tile_width: int
    bezel: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        cols = self.cols

        rows = self.rows

        tile_height = self.tile_height

        tile_width = self.tile_width

        bezel = self.bezel

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "cols": cols,
                "rows": rows,
                "tile_height": tile_height,
                "tile_width": tile_width,
            }
        )
        if bezel is not UNSET:
            field_dict["bezel"] = bezel

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        cols = d.pop("cols")

        rows = d.pop("rows")

        tile_height = d.pop("tile_height")

        tile_width = d.pop("tile_width")

        bezel = d.pop("bezel", UNSET)

        wall_grid = cls(
            cols=cols,
            rows=rows,
            tile_height=tile_height,
            tile_width=tile_width,
            bezel=bezel,
        )

        return wall_grid
