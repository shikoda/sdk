from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.stock_photo import StockPhoto


T = TypeVar("T", bound="SearchStockOutputBody")


@_attrs_define
class SearchStockOutputBody:
    """
    Attributes:
        next_ (bool): There's another page
        photos (list[StockPhoto] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    next_: bool
    photos: list[StockPhoto] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        next_ = self.next_

        photos: list[dict[str, Any]] | None
        if isinstance(self.photos, list):
            photos = []
            for photos_type_0_item_data in self.photos:
                photos_type_0_item = photos_type_0_item_data.to_dict()
                photos.append(photos_type_0_item)

        else:
            photos = self.photos

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "next": next_,
                "photos": photos,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.stock_photo import StockPhoto  # noqa: PLC0415

        d = dict(src_dict)
        next_ = d.pop("next")

        def _parse_photos(data: object) -> list[StockPhoto] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                photos_type_0 = []
                _photos_type_0 = data
                for photos_type_0_item_data in _photos_type_0:
                    photos_type_0_item = StockPhoto.from_dict(photos_type_0_item_data)

                    photos_type_0.append(photos_type_0_item)

                return photos_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[StockPhoto] | None, data)

        photos = _parse_photos(d.pop("photos"))

        schema = d.pop("$schema", UNSET)

        search_stock_output_body = cls(
            next_=next_,
            photos=photos,
            schema=schema,
        )

        return search_stock_output_body
