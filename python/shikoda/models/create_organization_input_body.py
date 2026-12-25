from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateOrganizationInputBody")


@_attrs_define
class CreateOrganizationInputBody:
    """
    Attributes:
        name (str):
        schema (str | Unset): A URL to the JSON Schema for this object.
        partner_id (UUID | Unset): The partner whose customer it is (you're on its staff, or on the staff of a partner
            over it); without it on a partner's address, that partner (or yours under it)
    """

    name: str
    schema: str | Unset = UNSET
    partner_id: UUID | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        schema = self.schema

        partner_id: str | Unset = UNSET
        if not isinstance(self.partner_id, Unset):
            partner_id = str(self.partner_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if partner_id is not UNSET:
            field_dict["partner_id"] = partner_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        schema = d.pop("$schema", UNSET)

        _partner_id = d.pop("partner_id", UNSET)
        partner_id: UUID | Unset
        if isinstance(_partner_id, Unset):
            partner_id = UNSET
        else:
            partner_id = UUID(_partner_id)

        create_organization_input_body = cls(
            name=name,
            schema=schema,
            partner_id=partner_id,
        )

        return create_organization_input_body
