from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="ReviewDeploymentInputBody")


@_attrs_define
class ReviewDeploymentInputBody:
    """
    Attributes:
        schema (str | Unset): A URL to the JSON Schema for this object.
        note (str | Unset): Why (the maker sees it)
    """

    schema: str | Unset = UNSET
    note: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        schema = self.schema

        note = self.note

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if note is not UNSET:
            field_dict["note"] = note

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        schema = d.pop("$schema", UNSET)

        note = d.pop("note", UNSET)

        review_deployment_input_body = cls(
            schema=schema,
            note=note,
        )

        return review_deployment_input_body
