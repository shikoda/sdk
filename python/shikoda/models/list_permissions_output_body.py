from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.def_ import Def


T = TypeVar("T", bound="ListPermissionsOutputBody")


@_attrs_define
class ListPermissionsOutputBody:
    """
    Attributes:
        permissions (list[Def] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    permissions: list[Def] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        permissions: list[dict[str, Any]] | None
        if isinstance(self.permissions, list):
            permissions = []
            for permissions_type_0_item_data in self.permissions:
                permissions_type_0_item = permissions_type_0_item_data.to_dict()
                permissions.append(permissions_type_0_item)

        else:
            permissions = self.permissions

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "permissions": permissions,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.def_ import Def  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_permissions(data: object) -> list[Def] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                permissions_type_0 = []
                _permissions_type_0 = data
                for permissions_type_0_item_data in _permissions_type_0:
                    permissions_type_0_item = Def.from_dict(permissions_type_0_item_data)

                    permissions_type_0.append(permissions_type_0_item)

                return permissions_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[Def] | None, data)

        permissions = _parse_permissions(d.pop("permissions"))

        schema = d.pop("$schema", UNSET)

        list_permissions_output_body = cls(
            permissions=permissions,
            schema=schema,
        )

        return list_permissions_output_body
