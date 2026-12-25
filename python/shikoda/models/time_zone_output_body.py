from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="TimeZoneOutputBody")


@_attrs_define
class TimeZoneOutputBody:
    """
    Attributes:
        time_zone (str):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    time_zone: str
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        time_zone = self.time_zone

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "time_zone": time_zone,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        time_zone = d.pop("time_zone")

        schema = d.pop("$schema", UNSET)

        time_zone_output_body = cls(
            time_zone=time_zone,
            schema=schema,
        )

        return time_zone_output_body
