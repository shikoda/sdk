from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.location_ref import LocationRef
    from ..models.role_ref import RoleRef
    from ..models.user import User


T = TypeVar("T", bound="Team")


@_attrs_define
class Team:
    """
    Attributes:
        created_at (datetime.datetime):
        id (UUID):
        locations (list[LocationRef] | None): Where location permissions hold; empty is everywhere
        members (list[User] | None):
        name (str):
        role (RoleRef):
        schema (str | Unset): A URL to the JSON Schema for this object.
        description (str | Unset):
    """

    created_at: datetime.datetime
    id: UUID
    locations: list[LocationRef] | None
    members: list[User] | None
    name: str
    role: RoleRef
    schema: str | Unset = UNSET
    description: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        created_at = self.created_at.isoformat()

        id = str(self.id)

        locations: list[dict[str, Any]] | None
        if isinstance(self.locations, list):
            locations = []
            for locations_type_0_item_data in self.locations:
                locations_type_0_item = locations_type_0_item_data.to_dict()
                locations.append(locations_type_0_item)

        else:
            locations = self.locations

        members: list[dict[str, Any]] | None
        if isinstance(self.members, list):
            members = []
            for members_type_0_item_data in self.members:
                members_type_0_item = members_type_0_item_data.to_dict()
                members.append(members_type_0_item)

        else:
            members = self.members

        name = self.name

        role = self.role.to_dict()

        schema = self.schema

        description = self.description

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "created_at": created_at,
                "id": id,
                "locations": locations,
                "members": members,
                "name": name,
                "role": role,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if description is not UNSET:
            field_dict["description"] = description

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.location_ref import LocationRef  # noqa: PLC0415
        from ..models.role_ref import RoleRef  # noqa: PLC0415
        from ..models.user import User  # noqa: PLC0415

        d = dict(src_dict)
        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        id = UUID(d.pop("id"))

        def _parse_locations(data: object) -> list[LocationRef] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                locations_type_0 = []
                _locations_type_0 = data
                for locations_type_0_item_data in _locations_type_0:
                    locations_type_0_item = LocationRef.from_dict(locations_type_0_item_data)

                    locations_type_0.append(locations_type_0_item)

                return locations_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[LocationRef] | None, data)

        locations = _parse_locations(d.pop("locations"))

        def _parse_members(data: object) -> list[User] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                members_type_0 = []
                _members_type_0 = data
                for members_type_0_item_data in _members_type_0:
                    members_type_0_item = User.from_dict(members_type_0_item_data)

                    members_type_0.append(members_type_0_item)

                return members_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[User] | None, data)

        members = _parse_members(d.pop("members"))

        name = d.pop("name")

        role = RoleRef.from_dict(d.pop("role"))

        schema = d.pop("$schema", UNSET)

        description = d.pop("description", UNSET)

        team = cls(
            created_at=created_at,
            id=id,
            locations=locations,
            members=members,
            name=name,
            role=role,
            schema=schema,
            description=description,
        )

        return team
