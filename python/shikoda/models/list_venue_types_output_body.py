from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.type_ import Type


T = TypeVar("T", bound="ListVenueTypesOutputBody")


@_attrs_define
class ListVenueTypesOutputBody:
    """
    Attributes:
        categories (list[Type] | None):
        version (str):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    categories: list[Type] | None
    version: str
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        categories: list[dict[str, Any]] | None
        if isinstance(self.categories, list):
            categories = []
            for categories_type_0_item_data in self.categories:
                categories_type_0_item = categories_type_0_item_data.to_dict()
                categories.append(categories_type_0_item)

        else:
            categories = self.categories

        version = self.version

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "categories": categories,
                "version": version,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.type_ import Type  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_categories(data: object) -> list[Type] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                categories_type_0 = []
                _categories_type_0 = data
                for categories_type_0_item_data in _categories_type_0:
                    categories_type_0_item = Type.from_dict(categories_type_0_item_data)

                    categories_type_0.append(categories_type_0_item)

                return categories_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[Type] | None, data)

        categories = _parse_categories(d.pop("categories"))

        version = d.pop("version")

        schema = d.pop("$schema", UNSET)

        list_venue_types_output_body = cls(
            categories=categories,
            version=version,
            schema=schema,
        )

        return list_venue_types_output_body
