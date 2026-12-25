from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.screen_tag import ScreenTag


T = TypeVar("T", bound="ListScreenTagsOutputBody")


@_attrs_define
class ListScreenTagsOutputBody:
    """
    Attributes:
        tags (list[ScreenTag] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    tags: list[ScreenTag] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        tags: list[dict[str, Any]] | None
        if isinstance(self.tags, list):
            tags = []
            for tags_type_0_item_data in self.tags:
                tags_type_0_item = tags_type_0_item_data.to_dict()
                tags.append(tags_type_0_item)

        else:
            tags = self.tags

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "tags": tags,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.screen_tag import ScreenTag  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_tags(data: object) -> list[ScreenTag] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                tags_type_0 = []
                _tags_type_0 = data
                for tags_type_0_item_data in _tags_type_0:
                    tags_type_0_item = ScreenTag.from_dict(tags_type_0_item_data)

                    tags_type_0.append(tags_type_0_item)

                return tags_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ScreenTag] | None, data)

        tags = _parse_tags(d.pop("tags"))

        schema = d.pop("$schema", UNSET)

        list_screen_tags_output_body = cls(
            tags=tags,
            schema=schema,
        )

        return list_screen_tags_output_body
