from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.content_use import ContentUse


T = TypeVar("T", bound="ContentUsageOutputBody")


@_attrs_define
class ContentUsageOutputBody:
    """
    Attributes:
        usage (list[ContentUse] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    usage: list[ContentUse] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        usage: list[dict[str, Any]] | None
        if isinstance(self.usage, list):
            usage = []
            for usage_type_0_item_data in self.usage:
                usage_type_0_item = usage_type_0_item_data.to_dict()
                usage.append(usage_type_0_item)

        else:
            usage = self.usage

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "usage": usage,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.content_use import ContentUse  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_usage(data: object) -> list[ContentUse] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                usage_type_0 = []
                _usage_type_0 = data
                for usage_type_0_item_data in _usage_type_0:
                    usage_type_0_item = ContentUse.from_dict(usage_type_0_item_data)

                    usage_type_0.append(usage_type_0_item)

                return usage_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ContentUse] | None, data)

        usage = _parse_usage(d.pop("usage"))

        schema = d.pop("$schema", UNSET)

        content_usage_output_body = cls(
            usage=usage,
            schema=schema,
        )

        return content_usage_output_body
