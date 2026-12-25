from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.coordinates import Coordinates
    from ..models.hours import Hours


T = TypeVar("T", bound="Location")


@_attrs_define
class Location:
    """
    Attributes:
        created_at (datetime.datetime):
        id (UUID):
        name (str):
        organization_id (UUID):
        screen_count (int):
        updated_at (datetime.datetime):
        schema (str | Unset): A URL to the JSON Schema for this object.
        address (str | Unset):
        city (str | Unset):
        coordinates (Coordinates | Unset):
        country (str | Unset): ISO 3166-1 alpha-2 country code
        postal_code (str | Unset):
        screen_hours (list[Hours] | None | Unset): When its screens are on, in its time zone; none: always. Outside them
            players turn their displays off (or show black), except for alerts
        time_zone (str | Unset): Schedules run in it
        venue_type (int | Unset): What kind of place it is, for ad exchanges: an OpenOOH venue type id (list-venue-
            types)
        venue_type_name (str | Unset): Its venue type's name, in English
    """

    created_at: datetime.datetime
    id: UUID
    name: str
    organization_id: UUID
    screen_count: int
    updated_at: datetime.datetime
    schema: str | Unset = UNSET
    address: str | Unset = UNSET
    city: str | Unset = UNSET
    coordinates: Coordinates | Unset = UNSET
    country: str | Unset = UNSET
    postal_code: str | Unset = UNSET
    screen_hours: list[Hours] | None | Unset = UNSET
    time_zone: str | Unset = UNSET
    venue_type: int | Unset = UNSET
    venue_type_name: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        created_at = self.created_at.isoformat()

        id = str(self.id)

        name = self.name

        organization_id = str(self.organization_id)

        screen_count = self.screen_count

        updated_at = self.updated_at.isoformat()

        schema = self.schema

        address = self.address

        city = self.city

        coordinates: dict[str, Any] | Unset = UNSET
        if not isinstance(self.coordinates, Unset):
            coordinates = self.coordinates.to_dict()

        country = self.country

        postal_code = self.postal_code

        screen_hours: list[dict[str, Any]] | None | Unset
        if isinstance(self.screen_hours, Unset):
            screen_hours = UNSET
        elif isinstance(self.screen_hours, list):
            screen_hours = []
            for screen_hours_type_0_item_data in self.screen_hours:
                screen_hours_type_0_item = screen_hours_type_0_item_data.to_dict()
                screen_hours.append(screen_hours_type_0_item)

        else:
            screen_hours = self.screen_hours

        time_zone = self.time_zone

        venue_type = self.venue_type

        venue_type_name = self.venue_type_name

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "created_at": created_at,
                "id": id,
                "name": name,
                "organization_id": organization_id,
                "screen_count": screen_count,
                "updated_at": updated_at,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if address is not UNSET:
            field_dict["address"] = address
        if city is not UNSET:
            field_dict["city"] = city
        if coordinates is not UNSET:
            field_dict["coordinates"] = coordinates
        if country is not UNSET:
            field_dict["country"] = country
        if postal_code is not UNSET:
            field_dict["postal_code"] = postal_code
        if screen_hours is not UNSET:
            field_dict["screen_hours"] = screen_hours
        if time_zone is not UNSET:
            field_dict["time_zone"] = time_zone
        if venue_type is not UNSET:
            field_dict["venue_type"] = venue_type
        if venue_type_name is not UNSET:
            field_dict["venue_type_name"] = venue_type_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.coordinates import Coordinates  # noqa: PLC0415
        from ..models.hours import Hours  # noqa: PLC0415

        d = dict(src_dict)
        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        id = UUID(d.pop("id"))

        name = d.pop("name")

        organization_id = UUID(d.pop("organization_id"))

        screen_count = d.pop("screen_count")

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        schema = d.pop("$schema", UNSET)

        address = d.pop("address", UNSET)

        city = d.pop("city", UNSET)

        _coordinates = d.pop("coordinates", UNSET)
        coordinates: Coordinates | Unset
        if isinstance(_coordinates, Unset):
            coordinates = UNSET
        else:
            coordinates = Coordinates.from_dict(_coordinates)

        country = d.pop("country", UNSET)

        postal_code = d.pop("postal_code", UNSET)

        def _parse_screen_hours(data: object) -> list[Hours] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                screen_hours_type_0 = []
                _screen_hours_type_0 = data
                for screen_hours_type_0_item_data in _screen_hours_type_0:
                    screen_hours_type_0_item = Hours.from_dict(screen_hours_type_0_item_data)

                    screen_hours_type_0.append(screen_hours_type_0_item)

                return screen_hours_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[Hours] | None | Unset, data)

        screen_hours = _parse_screen_hours(d.pop("screen_hours", UNSET))

        time_zone = d.pop("time_zone", UNSET)

        venue_type = d.pop("venue_type", UNSET)

        venue_type_name = d.pop("venue_type_name", UNSET)

        location = cls(
            created_at=created_at,
            id=id,
            name=name,
            organization_id=organization_id,
            screen_count=screen_count,
            updated_at=updated_at,
            schema=schema,
            address=address,
            city=city,
            coordinates=coordinates,
            country=country,
            postal_code=postal_code,
            screen_hours=screen_hours,
            time_zone=time_zone,
            venue_type=venue_type,
            venue_type_name=venue_type_name,
        )

        return location
