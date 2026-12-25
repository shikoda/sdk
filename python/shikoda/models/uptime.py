from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.uptime_day import UptimeDay
    from ..models.uptime_location import UptimeLocation
    from ..models.uptime_screen import UptimeScreen
    from ..models.uptime_sum import UptimeSum


T = TypeVar("T", bound="Uptime")


@_attrs_define
class Uptime:
    """
    Attributes:
        days (list[UptimeDay] | None):
        locations (list[UptimeLocation] | None): Least up first
        screens (list[UptimeScreen] | None): Least up first; those not reporting last
        total (UptimeSum):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    days: list[UptimeDay] | None
    locations: list[UptimeLocation] | None
    screens: list[UptimeScreen] | None
    total: UptimeSum
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        days: list[dict[str, Any]] | None
        if isinstance(self.days, list):
            days = []
            for days_type_0_item_data in self.days:
                days_type_0_item = days_type_0_item_data.to_dict()
                days.append(days_type_0_item)

        else:
            days = self.days

        locations: list[dict[str, Any]] | None
        if isinstance(self.locations, list):
            locations = []
            for locations_type_0_item_data in self.locations:
                locations_type_0_item = locations_type_0_item_data.to_dict()
                locations.append(locations_type_0_item)

        else:
            locations = self.locations

        screens: list[dict[str, Any]] | None
        if isinstance(self.screens, list):
            screens = []
            for screens_type_0_item_data in self.screens:
                screens_type_0_item = screens_type_0_item_data.to_dict()
                screens.append(screens_type_0_item)

        else:
            screens = self.screens

        total = self.total.to_dict()

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "days": days,
                "locations": locations,
                "screens": screens,
                "total": total,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.uptime_day import UptimeDay  # noqa: PLC0415
        from ..models.uptime_location import UptimeLocation  # noqa: PLC0415
        from ..models.uptime_screen import UptimeScreen  # noqa: PLC0415
        from ..models.uptime_sum import UptimeSum  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_days(data: object) -> list[UptimeDay] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                days_type_0 = []
                _days_type_0 = data
                for days_type_0_item_data in _days_type_0:
                    days_type_0_item = UptimeDay.from_dict(days_type_0_item_data)

                    days_type_0.append(days_type_0_item)

                return days_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UptimeDay] | None, data)

        days = _parse_days(d.pop("days"))

        def _parse_locations(data: object) -> list[UptimeLocation] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                locations_type_0 = []
                _locations_type_0 = data
                for locations_type_0_item_data in _locations_type_0:
                    locations_type_0_item = UptimeLocation.from_dict(locations_type_0_item_data)

                    locations_type_0.append(locations_type_0_item)

                return locations_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UptimeLocation] | None, data)

        locations = _parse_locations(d.pop("locations"))

        def _parse_screens(data: object) -> list[UptimeScreen] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                screens_type_0 = []
                _screens_type_0 = data
                for screens_type_0_item_data in _screens_type_0:
                    screens_type_0_item = UptimeScreen.from_dict(screens_type_0_item_data)

                    screens_type_0.append(screens_type_0_item)

                return screens_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UptimeScreen] | None, data)

        screens = _parse_screens(d.pop("screens"))

        total = UptimeSum.from_dict(d.pop("total"))

        schema = d.pop("$schema", UNSET)

        uptime = cls(
            days=days,
            locations=locations,
            screens=screens,
            total=total,
            schema=schema,
        )

        return uptime
