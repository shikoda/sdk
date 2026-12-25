from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="PlayerReleaseOutputBody")


@_attrs_define
class PlayerReleaseOutputBody:
    """
    Attributes:
        date (str): YYYY-MM-DD
        version (str): e.g. 0.7.0
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    date: str
    version: str
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        date = self.date

        version = self.version

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "date": date,
                "version": version,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        date = d.pop("date")

        version = d.pop("version")

        schema = d.pop("$schema", UNSET)

        player_release_output_body = cls(
            date=date,
            version=version,
            schema=schema,
        )

        return player_release_output_body
