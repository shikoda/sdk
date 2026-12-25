from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.wall import Wall


T = TypeVar("T", bound="ListWallsOutputBody")


@_attrs_define
class ListWallsOutputBody:
    """
    Attributes:
        walls (list[Wall] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    walls: list[Wall] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        walls: list[dict[str, Any]] | None
        if isinstance(self.walls, list):
            walls = []
            for walls_type_0_item_data in self.walls:
                walls_type_0_item = walls_type_0_item_data.to_dict()
                walls.append(walls_type_0_item)

        else:
            walls = self.walls

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "walls": walls,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.wall import Wall  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_walls(data: object) -> list[Wall] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                walls_type_0 = []
                _walls_type_0 = data
                for walls_type_0_item_data in _walls_type_0:
                    walls_type_0_item = Wall.from_dict(walls_type_0_item_data)

                    walls_type_0.append(walls_type_0_item)

                return walls_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[Wall] | None, data)

        walls = _parse_walls(d.pop("walls"))

        schema = d.pop("$schema", UNSET)

        list_walls_output_body = cls(
            walls=walls,
            schema=schema,
        )

        return list_walls_output_body
