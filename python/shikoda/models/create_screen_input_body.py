from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateScreenInputBody")


@_attrs_define
class CreateScreenInputBody:
    """
    Attributes:
        location_id (UUID): Where the screen is: one of the organization's locations
        name (str):
        schema (str | Unset): A URL to the JSON Schema for this object.
        pairing_code (str | Unset): The code a player shows: pairs it at once, and no pairing key is made
    """

    location_id: UUID
    name: str
    schema: str | Unset = UNSET
    pairing_code: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        location_id = str(self.location_id)

        name = self.name

        schema = self.schema

        pairing_code = self.pairing_code

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "location_id": location_id,
                "name": name,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if pairing_code is not UNSET:
            field_dict["pairing_code"] = pairing_code

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        location_id = UUID(d.pop("location_id"))

        name = d.pop("name")

        schema = d.pop("$schema", UNSET)

        pairing_code = d.pop("pairing_code", UNSET)

        create_screen_input_body = cls(
            location_id=location_id,
            name=name,
            schema=schema,
            pairing_code=pairing_code,
        )

        return create_screen_input_body
