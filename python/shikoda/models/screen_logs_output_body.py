from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="ScreenLogsOutputBody")


@_attrs_define
class ScreenLogsOutputBody:
    """
    Attributes:
        taken_at (datetime.datetime): When the player sent it
        text (str): One line each: time, level, what happened
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    taken_at: datetime.datetime
    text: str
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        taken_at = self.taken_at.isoformat()

        text = self.text

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "taken_at": taken_at,
                "text": text,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        taken_at = datetime.datetime.fromisoformat(d.pop("taken_at"))

        text = d.pop("text")

        schema = d.pop("$schema", UNSET)

        screen_logs_output_body = cls(
            taken_at=taken_at,
            text=text,
            schema=schema,
        )

        return screen_logs_output_body
