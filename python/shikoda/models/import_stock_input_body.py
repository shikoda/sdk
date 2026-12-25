from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.import_stock_input_body_provider import ImportStockInputBodyProvider
from ..types import UNSET, Unset

T = TypeVar("T", bound="ImportStockInputBody")


@_attrs_define
class ImportStockInputBody:
    """
    Attributes:
        ids (list[str] | None): The photos', videos' or Rive animations' ids in that catalog (from search-stock-images)
        provider (ImportStockInputBodyProvider):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    ids: list[str] | None
    provider: ImportStockInputBodyProvider
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        ids: list[str] | None
        if isinstance(self.ids, list):
            ids = self.ids

        else:
            ids = self.ids

        provider = self.provider.value

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "ids": ids,
                "provider": provider,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_ids(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                ids_type_0 = cast(list[str], data)

                return ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        ids = _parse_ids(d.pop("ids"))

        provider = ImportStockInputBodyProvider(d.pop("provider"))

        schema = d.pop("$schema", UNSET)

        import_stock_input_body = cls(
            ids=ids,
            provider=provider,
            schema=schema,
        )

        return import_stock_input_body
