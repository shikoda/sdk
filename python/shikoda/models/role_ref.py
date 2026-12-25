from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="RoleRef")


@_attrs_define
class RoleRef:
    """
    Attributes:
        id (str): owner, admin, member, viewer, none, or a custom role's id
        name (str):
        custom (bool | Unset):
    """

    id: str
    name: str
    custom: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        custom = self.custom

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "name": name,
            }
        )
        if custom is not UNSET:
            field_dict["custom"] = custom

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        custom = d.pop("custom", UNSET)

        role_ref = cls(
            id=id,
            name=name,
            custom=custom,
        )

        return role_ref
