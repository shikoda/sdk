from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="ConnectMCPServerInputBody")


@_attrs_define
class ConnectMCPServerInputBody:
    """
    Attributes:
        schema (str | Unset): A URL to the JSON Schema for this object.
        return_to (str | Unset): Where the browser goes afterwards: a path on this API or the app
    """

    schema: str | Unset = UNSET
    return_to: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        schema = self.schema

        return_to = self.return_to

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if return_to is not UNSET:
            field_dict["return_to"] = return_to

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        schema = d.pop("$schema", UNSET)

        return_to = d.pop("return_to", UNSET)

        connect_mcp_server_input_body = cls(
            schema=schema,
            return_to=return_to,
        )

        return connect_mcp_server_input_body
