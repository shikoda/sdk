from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateSensorInputBody")


@_attrs_define
class CreateSensorInputBody:
    """
    Attributes:
        location_id (UUID): Where it is
        name (str):
        schema (str | Unset): A URL to the JSON Schema for this object.
        screen_ids (list[str] | None | Unset): The screens its people can see (at the location). Leave out for every
            screen there without a sensor of its own
    """

    location_id: UUID
    name: str
    schema: str | Unset = UNSET
    screen_ids: list[str] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        location_id = str(self.location_id)

        name = self.name

        schema = self.schema

        screen_ids: list[str] | None | Unset
        if isinstance(self.screen_ids, Unset):
            screen_ids = UNSET
        elif isinstance(self.screen_ids, list):
            screen_ids = self.screen_ids

        else:
            screen_ids = self.screen_ids

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "location_id": location_id,
                "name": name,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if screen_ids is not UNSET:
            field_dict["screen_ids"] = screen_ids

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        location_id = UUID(d.pop("location_id"))

        name = d.pop("name")

        schema = d.pop("$schema", UNSET)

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

        create_sensor_input_body = cls(
            location_id=location_id,
            name=name,
            schema=schema,
            screen_ids=screen_ids,
        )

        return create_sensor_input_body
