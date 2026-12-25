from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="LinkCanvaOutputBody")


@_attrs_define
class LinkCanvaOutputBody:
    """
    Attributes:
        url (str): Canva's consent page
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    url: str
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        url = self.url

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "url": url,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        url = d.pop("url")

        schema = d.pop("$schema", UNSET)

        link_canva_output_body = cls(
            url=url,
            schema=schema,
        )

        return link_canva_output_body
