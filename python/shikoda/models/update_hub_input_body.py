from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateHubInputBody")


@_attrs_define
class UpdateHubInputBody:
    """
    Attributes:
        schema (str | Unset): A URL to the JSON Schema for this object.
        location_id (str | Unset): Another of the organization's locations; "" for none
        name (str | Unset):
    """

    schema: str | Unset = UNSET
    location_id: str | Unset = UNSET
    name: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        schema = self.schema

        location_id = self.location_id

        name = self.name

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if location_id is not UNSET:
            field_dict["location_id"] = location_id
        if name is not UNSET:
            field_dict["name"] = name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        schema = d.pop("$schema", UNSET)

        location_id = d.pop("location_id", UNSET)

        name = d.pop("name", UNSET)

        update_hub_input_body = cls(
            schema=schema,
            location_id=location_id,
            name=name,
        )

        return update_hub_input_body
