from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateSensorInputBody")


@_attrs_define
class UpdateSensorInputBody:
    """
    Attributes:
        schema (str | Unset): A URL to the JSON Schema for this object.
        location_id (UUID | Unset): Moving it takes its screens off, unless screen_ids says others
        name (str | Unset):
        screen_ids (list[str] | Unset): Empty: every screen at the location without a sensor of its own
    """

    schema: str | Unset = UNSET
    location_id: UUID | Unset = UNSET
    name: str | Unset = UNSET
    screen_ids: list[str] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        schema = self.schema

        location_id: str | Unset = UNSET
        if not isinstance(self.location_id, Unset):
            location_id = str(self.location_id)

        name = self.name

        screen_ids: list[str] | Unset = UNSET
        if not isinstance(self.screen_ids, Unset):
            screen_ids = self.screen_ids

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if location_id is not UNSET:
            field_dict["location_id"] = location_id
        if name is not UNSET:
            field_dict["name"] = name
        if screen_ids is not UNSET:
            field_dict["screen_ids"] = screen_ids

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        schema = d.pop("$schema", UNSET)

        _location_id = d.pop("location_id", UNSET)
        location_id: UUID | Unset
        if isinstance(_location_id, Unset):
            location_id = UNSET
        else:
            location_id = UUID(_location_id)

        name = d.pop("name", UNSET)

        screen_ids = cast(list[str], d.pop("screen_ids", UNSET))

        update_sensor_input_body = cls(
            schema=schema,
            location_id=location_id,
            name=name,
            screen_ids=screen_ids,
        )

        return update_sensor_input_body
