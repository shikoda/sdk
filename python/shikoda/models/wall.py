from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.wall_tile import WallTile


T = TypeVar("T", bound="Wall")


@_attrs_define
class Wall:
    """
    Attributes:
        created_at (datetime.datetime):
        height (int):
        id (str):
        location_id (UUID):
        name (str):
        tiles (list[WallTile] | None):
        updated_at (datetime.datetime):
        width (int):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    created_at: datetime.datetime
    height: int
    id: str
    location_id: UUID
    name: str
    tiles: list[WallTile] | None
    updated_at: datetime.datetime
    width: int
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        created_at = self.created_at.isoformat()

        height = self.height

        id = self.id

        location_id = str(self.location_id)

        name = self.name

        tiles: list[dict[str, Any]] | None
        if isinstance(self.tiles, list):
            tiles = []
            for tiles_type_0_item_data in self.tiles:
                tiles_type_0_item = tiles_type_0_item_data.to_dict()
                tiles.append(tiles_type_0_item)

        else:
            tiles = self.tiles

        updated_at = self.updated_at.isoformat()

        width = self.width

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "created_at": created_at,
                "height": height,
                "id": id,
                "location_id": location_id,
                "name": name,
                "tiles": tiles,
                "updated_at": updated_at,
                "width": width,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.wall_tile import WallTile  # noqa: PLC0415

        d = dict(src_dict)
        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        height = d.pop("height")

        id = d.pop("id")

        location_id = UUID(d.pop("location_id"))

        name = d.pop("name")

        def _parse_tiles(data: object) -> list[WallTile] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                tiles_type_0 = []
                _tiles_type_0 = data
                for tiles_type_0_item_data in _tiles_type_0:
                    tiles_type_0_item = WallTile.from_dict(tiles_type_0_item_data)

                    tiles_type_0.append(tiles_type_0_item)

                return tiles_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[WallTile] | None, data)

        tiles = _parse_tiles(d.pop("tiles"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        width = d.pop("width")

        schema = d.pop("$schema", UNSET)

        wall = cls(
            created_at=created_at,
            height=height,
            id=id,
            location_id=location_id,
            name=name,
            tiles=tiles,
            updated_at=updated_at,
            width=width,
            schema=schema,
        )

        return wall
