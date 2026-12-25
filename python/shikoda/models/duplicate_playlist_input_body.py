from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="DuplicatePlaylistInputBody")


@_attrs_define
class DuplicatePlaylistInputBody:
    """
    Attributes:
        schema (str | Unset): A URL to the JSON Schema for this object.
        name (str | Unset): The copy's name; “<name> (copy)” when left out
        version (int | Unset): The version to copy; the latest when left out
    """

    schema: str | Unset = UNSET
    name: str | Unset = UNSET
    version: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        schema = self.schema

        name = self.name

        version = self.version

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if name is not UNSET:
            field_dict["name"] = name
        if version is not UNSET:
            field_dict["version"] = version

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        schema = d.pop("$schema", UNSET)

        name = d.pop("name", UNSET)

        version = d.pop("version", UNSET)

        duplicate_playlist_input_body = cls(
            schema=schema,
            name=name,
            version=version,
        )

        return duplicate_playlist_input_body
