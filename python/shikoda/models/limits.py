from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="Limits")


@_attrs_define
class Limits:
    """
    Attributes:
        locations (int | None): null: no limit
        people (int | None): Its people, the owner included, and invitations still open; null: no limit
        screens (int | None): Screens that aren't revoked; null: no limit
        storage_bytes (int | None): What get-storage adds up to; null: no limit
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    locations: int | None
    people: int | None
    screens: int | None
    storage_bytes: int | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        locations: int | None
        locations = self.locations

        people: int | None
        people = self.people

        screens: int | None
        screens = self.screens

        storage_bytes: int | None
        storage_bytes = self.storage_bytes

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "locations": locations,
                "people": people,
                "screens": screens,
                "storage_bytes": storage_bytes,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_locations(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        locations = _parse_locations(d.pop("locations"))

        def _parse_people(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        people = _parse_people(d.pop("people"))

        def _parse_screens(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        screens = _parse_screens(d.pop("screens"))

        def _parse_storage_bytes(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        storage_bytes = _parse_storage_bytes(d.pop("storage_bytes"))

        schema = d.pop("$schema", UNSET)

        limits = cls(
            locations=locations,
            people=people,
            screens=screens,
            storage_bytes=storage_bytes,
            schema=schema,
        )

        return limits
