from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.sensor import Sensor


T = TypeVar("T", bound="ListSensorsOutputBody")


@_attrs_define
class ListSensorsOutputBody:
    """
    Attributes:
        sensors (list[Sensor] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    sensors: list[Sensor] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        sensors: list[dict[str, Any]] | None
        if isinstance(self.sensors, list):
            sensors = []
            for sensors_type_0_item_data in self.sensors:
                sensors_type_0_item = sensors_type_0_item_data.to_dict()
                sensors.append(sensors_type_0_item)

        else:
            sensors = self.sensors

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "sensors": sensors,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.sensor import Sensor  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_sensors(data: object) -> list[Sensor] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                sensors_type_0 = []
                _sensors_type_0 = data
                for sensors_type_0_item_data in _sensors_type_0:
                    sensors_type_0_item = Sensor.from_dict(sensors_type_0_item_data)

                    sensors_type_0.append(sensors_type_0_item)

                return sensors_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[Sensor] | None, data)

        sensors = _parse_sensors(d.pop("sensors"))

        schema = d.pop("$schema", UNSET)

        list_sensors_output_body = cls(
            sensors=sensors,
            schema=schema,
        )

        return list_sensors_output_body
