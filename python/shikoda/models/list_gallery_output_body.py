from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.gallery_widget import GalleryWidget


T = TypeVar("T", bound="ListGalleryOutputBody")


@_attrs_define
class ListGalleryOutputBody:
    """
    Attributes:
        widgets (list[GalleryWidget] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    widgets: list[GalleryWidget] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        widgets: list[dict[str, Any]] | None
        if isinstance(self.widgets, list):
            widgets = []
            for widgets_type_0_item_data in self.widgets:
                widgets_type_0_item = widgets_type_0_item_data.to_dict()
                widgets.append(widgets_type_0_item)

        else:
            widgets = self.widgets

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "widgets": widgets,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.gallery_widget import GalleryWidget  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_widgets(data: object) -> list[GalleryWidget] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                widgets_type_0 = []
                _widgets_type_0 = data
                for widgets_type_0_item_data in _widgets_type_0:
                    widgets_type_0_item = GalleryWidget.from_dict(widgets_type_0_item_data)

                    widgets_type_0.append(widgets_type_0_item)

                return widgets_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[GalleryWidget] | None, data)

        widgets = _parse_widgets(d.pop("widgets"))

        schema = d.pop("$schema", UNSET)

        list_gallery_output_body = cls(
            widgets=widgets,
            schema=schema,
        )

        return list_gallery_output_body
