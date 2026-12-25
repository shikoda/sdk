from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.role import Role


T = TypeVar("T", bound="ListRolesOutputBody")


@_attrs_define
class ListRolesOutputBody:
    """
    Attributes:
        roles (list[Role] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    roles: list[Role] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        roles: list[dict[str, Any]] | None
        if isinstance(self.roles, list):
            roles = []
            for roles_type_0_item_data in self.roles:
                roles_type_0_item = roles_type_0_item_data.to_dict()
                roles.append(roles_type_0_item)

        else:
            roles = self.roles

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "roles": roles,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.role import Role  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_roles(data: object) -> list[Role] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                roles_type_0 = []
                _roles_type_0 = data
                for roles_type_0_item_data in _roles_type_0:
                    roles_type_0_item = Role.from_dict(roles_type_0_item_data)

                    roles_type_0.append(roles_type_0_item)

                return roles_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[Role] | None, data)

        roles = _parse_roles(d.pop("roles"))

        schema = d.pop("$schema", UNSET)

        list_roles_output_body = cls(
            roles=roles,
            schema=schema,
        )

        return list_roles_output_body
