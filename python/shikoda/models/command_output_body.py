from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="CommandOutputBody")


@_attrs_define
class CommandOutputBody:
    """
    Attributes:
        command_id (UUID): For get-screen-command
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    command_id: UUID
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        command_id = str(self.command_id)

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "command_id": command_id,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        command_id = UUID(d.pop("command_id"))

        schema = d.pop("$schema", UNSET)

        command_output_body = cls(
            command_id=command_id,
            schema=schema,
        )

        return command_output_body
