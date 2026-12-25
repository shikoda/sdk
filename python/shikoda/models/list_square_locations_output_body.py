from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.square_location import SquareLocation


T = TypeVar("T", bound="ListSquareLocationsOutputBody")


@_attrs_define
class ListSquareLocationsOutputBody:
    """
    Attributes:
        locations (list[SquareLocation] | None): The main one first
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    locations: list[SquareLocation] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        locations: list[dict[str, Any]] | None
        if isinstance(self.locations, list):
            locations = []
            for locations_type_0_item_data in self.locations:
                locations_type_0_item = locations_type_0_item_data.to_dict()
                locations.append(locations_type_0_item)

        else:
            locations = self.locations

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "locations": locations,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.square_location import SquareLocation  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_locations(data: object) -> list[SquareLocation] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                locations_type_0 = []
                _locations_type_0 = data
                for locations_type_0_item_data in _locations_type_0:
                    locations_type_0_item = SquareLocation.from_dict(locations_type_0_item_data)

                    locations_type_0.append(locations_type_0_item)

                return locations_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[SquareLocation] | None, data)

        locations = _parse_locations(d.pop("locations"))

        schema = d.pop("$schema", UNSET)

        list_square_locations_output_body = cls(
            locations=locations,
            schema=schema,
        )

        return list_square_locations_output_body
