from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateContentInputBody")


@_attrs_define
class UpdateContentInputBody:
    """
    Attributes:
        schema (str | Unset): A URL to the JSON Schema for this object.
        name (str | Unset):
        tags (list[str] | None | Unset): Replaces them all
        template (bool | Unset): A design only: whether the organization's people can start new designs from it
    """

    schema: str | Unset = UNSET
    name: str | Unset = UNSET
    tags: list[str] | None | Unset = UNSET
    template: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        schema = self.schema

        name = self.name

        tags: list[str] | None | Unset
        if isinstance(self.tags, Unset):
            tags = UNSET
        elif isinstance(self.tags, list):
            tags = self.tags

        else:
            tags = self.tags

        template = self.template

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if name is not UNSET:
            field_dict["name"] = name
        if tags is not UNSET:
            field_dict["tags"] = tags
        if template is not UNSET:
            field_dict["template"] = template

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        schema = d.pop("$schema", UNSET)

        name = d.pop("name", UNSET)

        def _parse_tags(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                tags_type_0 = cast(list[str], data)

                return tags_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        tags = _parse_tags(d.pop("tags", UNSET))

        template = d.pop("template", UNSET)

        update_content_input_body = cls(
            schema=schema,
            name=name,
            tags=tags,
            template=template,
        )

        return update_content_input_body
