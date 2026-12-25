from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.content import Content


T = TypeVar("T", bound="ListContentOutputBody")


@_attrs_define
class ListContentOutputBody:
    """
    Attributes:
        content (list[Content] | None):
        more (bool):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    content: list[Content] | None
    more: bool
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        content: list[dict[str, Any]] | None
        if isinstance(self.content, list):
            content = []
            for content_type_0_item_data in self.content:
                content_type_0_item = content_type_0_item_data.to_dict()
                content.append(content_type_0_item)

        else:
            content = self.content

        more = self.more

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "content": content,
                "more": more,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.content import Content  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_content(data: object) -> list[Content] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                content_type_0 = []
                _content_type_0 = data
                for content_type_0_item_data in _content_type_0:
                    content_type_0_item = Content.from_dict(content_type_0_item_data)

                    content_type_0.append(content_type_0_item)

                return content_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[Content] | None, data)

        content = _parse_content(d.pop("content"))

        more = d.pop("more")

        schema = d.pop("$schema", UNSET)

        list_content_output_body = cls(
            content=content,
            more=more,
            schema=schema,
        )

        return list_content_output_body
