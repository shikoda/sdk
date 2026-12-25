from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="Role")


@_attrs_define
class Role:
    """
    Attributes:
        built_in (bool):
        id (str): A built-in key, or the custom role's id
        member_count (int):
        name (str):
        permissions (list[str] | None):
        team_count (int):
        schema (str | Unset): A URL to the JSON Schema for this object.
        description (str | Unset):
    """

    built_in: bool
    id: str
    member_count: int
    name: str
    permissions: list[str] | None
    team_count: int
    schema: str | Unset = UNSET
    description: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        built_in = self.built_in

        id = self.id

        member_count = self.member_count

        name = self.name

        permissions: list[str] | None
        if isinstance(self.permissions, list):
            permissions = self.permissions

        else:
            permissions = self.permissions

        team_count = self.team_count

        schema = self.schema

        description = self.description

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "built_in": built_in,
                "id": id,
                "member_count": member_count,
                "name": name,
                "permissions": permissions,
                "team_count": team_count,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if description is not UNSET:
            field_dict["description"] = description

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        built_in = d.pop("built_in")

        id = d.pop("id")

        member_count = d.pop("member_count")

        name = d.pop("name")

        def _parse_permissions(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                permissions_type_0 = cast(list[str], data)

                return permissions_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        permissions = _parse_permissions(d.pop("permissions"))

        team_count = d.pop("team_count")

        schema = d.pop("$schema", UNSET)

        description = d.pop("description", UNSET)

        role = cls(
            built_in=built_in,
            id=id,
            member_count=member_count,
            name=name,
            permissions=permissions,
            team_count=team_count,
            schema=schema,
            description=description,
        )

        return role
