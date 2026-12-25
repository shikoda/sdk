from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateMemberInputBody")


@_attrs_define
class UpdateMemberInputBody:
    """
    Attributes:
        role (str): admin, member, viewer, none (only what their teams give), or a custom role's id
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    role: str
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        role = self.role

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "role": role,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        role = d.pop("role")

        schema = d.pop("$schema", UNSET)

        update_member_input_body = cls(
            role=role,
            schema=schema,
        )

        return update_member_input_body
