from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.coordinates import Coordinates
    from ..models.hours import Hours


T = TypeVar("T", bound="UpdateLocationInputBody")


@_attrs_define
class UpdateLocationInputBody:
    """
    Attributes:
        schema (str | Unset): A URL to the JSON Schema for this object.
        address (str | Unset):
        city (str | Unset):
        clear_coordinates (bool | Unset): Forget the coordinates
        coordinates (Coordinates | Unset):
        country (str | Unset): ISO 3166-1 alpha-2 country code
        name (str | Unset):
        postal_code (str | Unset):
        screen_hours (list[Hours] | Unset): When its screens are on; [] for always
        time_zone (str | Unset):
        venue_type (int | Unset): What kind of place it is, for ad exchanges: an OpenOOH venue type id (list-venue-
            types), as specific as known; 0 clears it
    """

    schema: str | Unset = UNSET
    address: str | Unset = UNSET
    city: str | Unset = UNSET
    clear_coordinates: bool | Unset = UNSET
    coordinates: Coordinates | Unset = UNSET
    country: str | Unset = UNSET
    name: str | Unset = UNSET
    postal_code: str | Unset = UNSET
    screen_hours: list[Hours] | Unset = UNSET
    time_zone: str | Unset = UNSET
    venue_type: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        schema = self.schema

        address = self.address

        city = self.city

        clear_coordinates = self.clear_coordinates

        coordinates: dict[str, Any] | Unset = UNSET
        if not isinstance(self.coordinates, Unset):
            coordinates = self.coordinates.to_dict()

        country = self.country

        name = self.name

        postal_code = self.postal_code

        screen_hours: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.screen_hours, Unset):
            screen_hours = []
            for screen_hours_item_data in self.screen_hours:
                screen_hours_item = screen_hours_item_data.to_dict()
                screen_hours.append(screen_hours_item)

        time_zone = self.time_zone

        venue_type = self.venue_type

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if address is not UNSET:
            field_dict["address"] = address
        if city is not UNSET:
            field_dict["city"] = city
        if clear_coordinates is not UNSET:
            field_dict["clear_coordinates"] = clear_coordinates
        if coordinates is not UNSET:
            field_dict["coordinates"] = coordinates
        if country is not UNSET:
            field_dict["country"] = country
        if name is not UNSET:
            field_dict["name"] = name
        if postal_code is not UNSET:
            field_dict["postal_code"] = postal_code
        if screen_hours is not UNSET:
            field_dict["screen_hours"] = screen_hours
        if time_zone is not UNSET:
            field_dict["time_zone"] = time_zone
        if venue_type is not UNSET:
            field_dict["venue_type"] = venue_type

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.coordinates import Coordinates  # noqa: PLC0415
        from ..models.hours import Hours  # noqa: PLC0415

        d = dict(src_dict)
        schema = d.pop("$schema", UNSET)

        address = d.pop("address", UNSET)

        city = d.pop("city", UNSET)

        clear_coordinates = d.pop("clear_coordinates", UNSET)

        _coordinates = d.pop("coordinates", UNSET)
        coordinates: Coordinates | Unset
        if isinstance(_coordinates, Unset):
            coordinates = UNSET
        else:
            coordinates = Coordinates.from_dict(_coordinates)

        country = d.pop("country", UNSET)

        name = d.pop("name", UNSET)

        postal_code = d.pop("postal_code", UNSET)

        _screen_hours = d.pop("screen_hours", UNSET)
        screen_hours: list[Hours] | Unset = UNSET
        if _screen_hours is not UNSET:
            screen_hours = []
            for screen_hours_item_data in _screen_hours:
                screen_hours_item = Hours.from_dict(screen_hours_item_data)

                screen_hours.append(screen_hours_item)

        time_zone = d.pop("time_zone", UNSET)

        venue_type = d.pop("venue_type", UNSET)

        update_location_input_body = cls(
            schema=schema,
            address=address,
            city=city,
            clear_coordinates=clear_coordinates,
            coordinates=coordinates,
            country=country,
            name=name,
            postal_code=postal_code,
            screen_hours=screen_hours,
            time_zone=time_zone,
            venue_type=venue_type,
        )

        return update_location_input_body
