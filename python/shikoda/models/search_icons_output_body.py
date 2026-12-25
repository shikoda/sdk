from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.icon import Icon


T = TypeVar("T", bound="SearchIconsOutputBody")


@_attrs_define
class SearchIconsOutputBody:
    """
    Attributes:
        icons (list[Icon] | None):
        total (int): How many icons there are in all
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    icons: list[Icon] | None
    total: int
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        icons: list[dict[str, Any]] | None
        if isinstance(self.icons, list):
            icons = []
            for icons_type_0_item_data in self.icons:
                icons_type_0_item = icons_type_0_item_data.to_dict()
                icons.append(icons_type_0_item)

        else:
            icons = self.icons

        total = self.total

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "icons": icons,
                "total": total,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.icon import Icon  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_icons(data: object) -> list[Icon] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                icons_type_0 = []
                _icons_type_0 = data
                for icons_type_0_item_data in _icons_type_0:
                    icons_type_0_item = Icon.from_dict(icons_type_0_item_data)

                    icons_type_0.append(icons_type_0_item)

                return icons_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[Icon] | None, data)

        icons = _parse_icons(d.pop("icons"))

        total = d.pop("total")

        schema = d.pop("$schema", UNSET)

        search_icons_output_body = cls(
            icons=icons,
            total=total,
            schema=schema,
        )

        return search_icons_output_body
