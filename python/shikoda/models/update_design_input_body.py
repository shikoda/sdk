from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateDesignInputBody")


@_attrs_define
class UpdateDesignInputBody:
    """
    Attributes:
        document (Any):
        schema (str | Unset): A URL to the JSON Schema for this object.
        base_version (int | Unset): The version you changed; 409 when there's a newer one
        name (str | Unset):
    """

    document: Any
    schema: str | Unset = UNSET
    base_version: int | Unset = UNSET
    name: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        document = self.document

        schema = self.schema

        base_version = self.base_version

        name = self.name

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "document": document,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if base_version is not UNSET:
            field_dict["base_version"] = base_version
        if name is not UNSET:
            field_dict["name"] = name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        document = d.pop("document")

        schema = d.pop("$schema", UNSET)

        base_version = d.pop("base_version", UNSET)

        name = d.pop("name", UNSET)

        update_design_input_body = cls(
            document=document,
            schema=schema,
            base_version=base_version,
            name=name,
        )

        return update_design_input_body
