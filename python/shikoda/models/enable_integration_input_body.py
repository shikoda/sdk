from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="EnableIntegrationInputBody")


@_attrs_define
class EnableIntegrationInputBody:
    """
    Attributes:
        schema (str | Unset): A URL to the JSON Schema for this object.
        settings (Any | Unset): The integration's settings, e.g. stock-images: {"providers": ["pexels"]}
    """

    schema: str | Unset = UNSET
    settings: Any | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        schema = self.schema

        settings = self.settings

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if settings is not UNSET:
            field_dict["settings"] = settings

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        schema = d.pop("$schema", UNSET)

        settings = d.pop("settings", UNSET)

        enable_integration_input_body = cls(
            schema=schema,
            settings=settings,
        )

        return enable_integration_input_body
