from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.column import Column
    from ..models.playlist_rows_output_body_rows_type_0_item import PlaylistRowsOutputBodyRowsType0Item


T = TypeVar("T", bound="PlaylistRowsOutputBody")


@_attrs_define
class PlaylistRowsOutputBody:
    """
    Attributes:
        columns (list[Column] | None):
        rows (list[PlaylistRowsOutputBodyRowsType0Item] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    columns: list[Column] | None
    rows: list[PlaylistRowsOutputBodyRowsType0Item] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        columns: list[dict[str, Any]] | None
        if isinstance(self.columns, list):
            columns = []
            for columns_type_0_item_data in self.columns:
                columns_type_0_item = columns_type_0_item_data.to_dict()
                columns.append(columns_type_0_item)

        else:
            columns = self.columns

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
                "columns": columns,
                "rows": rows,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.column import Column  # noqa: PLC0415
        from ..models.playlist_rows_output_body_rows_type_0_item import PlaylistRowsOutputBodyRowsType0Item  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_columns(data: object) -> list[Column] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                columns_type_0 = []
                _columns_type_0 = data
                for columns_type_0_item_data in _columns_type_0:
                    columns_type_0_item = Column.from_dict(columns_type_0_item_data)

                    columns_type_0.append(columns_type_0_item)

                return columns_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[Column] | None, data)

        columns = _parse_columns(d.pop("columns"))

        def _parse_rows(data: object) -> list[PlaylistRowsOutputBodyRowsType0Item] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                rows_type_0 = []
                _rows_type_0 = data
                for rows_type_0_item_data in _rows_type_0:
                    rows_type_0_item = PlaylistRowsOutputBodyRowsType0Item.from_dict(rows_type_0_item_data)

                    rows_type_0.append(rows_type_0_item)

                return rows_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[PlaylistRowsOutputBodyRowsType0Item] | None, data)

        rows = _parse_rows(d.pop("rows"))

        schema = d.pop("$schema", UNSET)

        playlist_rows_output_body = cls(
            columns=columns,
            rows=rows,
            schema=schema,
        )

        return playlist_rows_output_body
