from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="TeamBody")


@_attrs_define
class TeamBody:
    """
    Attributes:
        schema (str | Unset): A URL to the JSON Schema for this object.
        all_locations (bool | Unset): Clear location_ids: everywhere
        description (str | Unset):
        location_ids (list[str] | None | Unset): Limit its location permissions (screens, locations) to these; empty is
            everywhere
        name (str | Unset):
        role (str | Unset): What it grants: admin, member, viewer, none, or a custom role's id (default member)
    """

    schema: str | Unset = UNSET
    all_locations: bool | Unset = UNSET
    description: str | Unset = UNSET
    location_ids: list[str] | None | Unset = UNSET
    name: str | Unset = UNSET
    role: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        schema = self.schema

        all_locations = self.all_locations

        description = self.description

        location_ids: list[str] | None | Unset
        if isinstance(self.location_ids, Unset):
            location_ids = UNSET
        elif isinstance(self.location_ids, list):
            location_ids = self.location_ids

        else:
            location_ids = self.location_ids

        name = self.name

        role = self.role

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if all_locations is not UNSET:
            field_dict["all_locations"] = all_locations
        if description is not UNSET:
            field_dict["description"] = description
        if location_ids is not UNSET:
            field_dict["location_ids"] = location_ids
        if name is not UNSET:
            field_dict["name"] = name
        if role is not UNSET:
            field_dict["role"] = role

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        schema = d.pop("$schema", UNSET)

        all_locations = d.pop("all_locations", UNSET)

        description = d.pop("description", UNSET)

        def _parse_location_ids(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                location_ids_type_0 = cast(list[str], data)

                return location_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        location_ids = _parse_location_ids(d.pop("location_ids", UNSET))

        name = d.pop("name", UNSET)

        role = d.pop("role", UNSET)

        team_body = cls(
            schema=schema,
            all_locations=all_locations,
            description=description,
            location_ids=location_ids,
            name=name,
            role=role,
        )

        return team_body
