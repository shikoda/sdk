from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.tile import Tile
    from ..models.wall_grid import WallGrid


T = TypeVar("T", bound="WallBody")


@_attrs_define
class WallBody:
    """
    Attributes:
        schema (str | Unset): A URL to the JSON Schema for this object.
        grid (WallGrid | Unset):
        height (int | Unset):
        location_id (UUID | Unset): create-wall only: where it is (its screens are there)
        name (str | Unset):
        screen_ids (list[str] | None | Unset): With grid: the screens row by row from the top left; "" leaves a cell
            empty
        tiles (list[Tile] | Unset): Instead of grid: the tiles
        width (int | Unset): Instead of grid: the canvas
    """

    schema: str | Unset = UNSET
    grid: WallGrid | Unset = UNSET
    height: int | Unset = UNSET
    location_id: UUID | Unset = UNSET
    name: str | Unset = UNSET
    screen_ids: list[str] | None | Unset = UNSET
    tiles: list[Tile] | Unset = UNSET
    width: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        schema = self.schema

        grid: dict[str, Any] | Unset = UNSET
        if not isinstance(self.grid, Unset):
            grid = self.grid.to_dict()

        height = self.height

        location_id: str | Unset = UNSET
        if not isinstance(self.location_id, Unset):
            location_id = str(self.location_id)

        name = self.name

        screen_ids: list[str] | None | Unset
        if isinstance(self.screen_ids, Unset):
            screen_ids = UNSET
        elif isinstance(self.screen_ids, list):
            screen_ids = self.screen_ids

        else:
            screen_ids = self.screen_ids

        tiles: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.tiles, Unset):
            tiles = []
            for tiles_item_data in self.tiles:
                tiles_item = tiles_item_data.to_dict()
                tiles.append(tiles_item)

        width = self.width

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if grid is not UNSET:
            field_dict["grid"] = grid
        if height is not UNSET:
            field_dict["height"] = height
        if location_id is not UNSET:
            field_dict["location_id"] = location_id
        if name is not UNSET:
            field_dict["name"] = name
        if screen_ids is not UNSET:
            field_dict["screen_ids"] = screen_ids
        if tiles is not UNSET:
            field_dict["tiles"] = tiles
        if width is not UNSET:
            field_dict["width"] = width

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.tile import Tile  # noqa: PLC0415
        from ..models.wall_grid import WallGrid  # noqa: PLC0415

        d = dict(src_dict)
        schema = d.pop("$schema", UNSET)

        _grid = d.pop("grid", UNSET)
        grid: WallGrid | Unset
        if isinstance(_grid, Unset):
            grid = UNSET
        else:
            grid = WallGrid.from_dict(_grid)

        height = d.pop("height", UNSET)

        _location_id = d.pop("location_id", UNSET)
        location_id: UUID | Unset
        if isinstance(_location_id, Unset):
            location_id = UNSET
        else:
            location_id = UUID(_location_id)

        name = d.pop("name", UNSET)

        def _parse_screen_ids(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                screen_ids_type_0 = cast(list[str], data)

                return screen_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        screen_ids = _parse_screen_ids(d.pop("screen_ids", UNSET))

        _tiles = d.pop("tiles", UNSET)
        tiles: list[Tile] | Unset = UNSET
        if _tiles is not UNSET:
            tiles = []
            for tiles_item_data in _tiles:
                tiles_item = Tile.from_dict(tiles_item_data)

                tiles.append(tiles_item)

        width = d.pop("width", UNSET)

        wall_body = cls(
            schema=schema,
            grid=grid,
            height=height,
            location_id=location_id,
            name=name,
            screen_ids=screen_ids,
            tiles=tiles,
            width=width,
        )

        return wall_body
