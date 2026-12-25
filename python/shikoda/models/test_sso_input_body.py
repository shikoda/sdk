from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="TestSSOInputBody")


@_attrs_define
class TestSSOInputBody:
    """
    Attributes:
        return_to (str): Where the browser comes back, with sso_test: a path on this API or an allowlisted origin
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    return_to: str
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        return_to = self.return_to

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "return_to": return_to,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        return_to = d.pop("return_to")

        schema = d.pop("$schema", UNSET)

        test_sso_input_body = cls(
            return_to=return_to,
            schema=schema,
        )

        return test_sso_input_body
