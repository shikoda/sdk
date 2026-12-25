from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.storage_row import StorageRow


T = TypeVar("T", bound="StorageOutputBody")


@_attrs_define
class StorageOutputBody:
    """
    Attributes:
        rows (list[StorageRow] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    rows: list[StorageRow] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        rows: list[dict[str, Any]] | None
        if isinstance(self.rows, list):
            rows = []
            for rows_type_0_item_data in self.rows:
                rows_type_0_item = rows_type_0_item_data.to_dict()
                rows.append(rows_type_0_item)

        else:
            rows = self.rows

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "rows": rows,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.storage_row import StorageRow  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_rows(data: object) -> list[StorageRow] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                rows_type_0 = []
                _rows_type_0 = data
                for rows_type_0_item_data in _rows_type_0:
                    rows_type_0_item = StorageRow.from_dict(rows_type_0_item_data)

                    rows_type_0.append(rows_type_0_item)

                return rows_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[StorageRow] | None, data)

        rows = _parse_rows(d.pop("rows"))

        schema = d.pop("$schema", UNSET)

        storage_output_body = cls(
            rows=rows,
            schema=schema,
        )

        return storage_output_body
