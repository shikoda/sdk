from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.inspect_data_url_output_body_format import InspectDataURLOutputBodyFormat
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.column import Column
    from ..models.inspect_data_url_output_body_rows_type_0_item import InspectDataURLOutputBodyRowsType0Item


T = TypeVar("T", bound="InspectDataURLOutputBody")


@_attrs_define
class InspectDataURLOutputBody:
    """
    Attributes:
        columns (list[Column] | None):
        format_ (InspectDataURLOutputBodyFormat):
        row_count (int):
        rows (list[InspectDataURLOutputBodyRowsType0Item] | None): The first 20
        schema (str | Unset): A URL to the JSON Schema for this object.
        rows_paths (list[str] | None | Unset): JSON: where arrays of rows are, biggest first
    """

    columns: list[Column] | None
    format_: InspectDataURLOutputBodyFormat
    row_count: int
    rows: list[InspectDataURLOutputBodyRowsType0Item] | None
    schema: str | Unset = UNSET
    rows_paths: list[str] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        columns: list[dict[str, Any]] | None
        if isinstance(self.columns, list):
            columns = []
            for columns_type_0_item_data in self.columns:
                columns_type_0_item = columns_type_0_item_data.to_dict()
                columns.append(columns_type_0_item)

        else:
            columns = self.columns

        format_ = self.format_.value

        row_count = self.row_count

        rows: list[dict[str, Any]] | None
        if isinstance(self.rows, list):
            rows = []
            for rows_type_0_item_data in self.rows:
                rows_type_0_item = rows_type_0_item_data.to_dict()
                rows.append(rows_type_0_item)

        else:
            rows = self.rows

        schema = self.schema

        rows_paths: list[str] | None | Unset
        if isinstance(self.rows_paths, Unset):
            rows_paths = UNSET
        elif isinstance(self.rows_paths, list):
            rows_paths = self.rows_paths

        else:
            rows_paths = self.rows_paths

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "columns": columns,
                "format": format_,
                "row_count": row_count,
                "rows": rows,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if rows_paths is not UNSET:
            field_dict["rows_paths"] = rows_paths

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.column import Column  # noqa: PLC0415
        from ..models.inspect_data_url_output_body_rows_type_0_item import InspectDataURLOutputBodyRowsType0Item  # noqa: PLC0415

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

        format_ = InspectDataURLOutputBodyFormat(d.pop("format"))

        row_count = d.pop("row_count")

        def _parse_rows(data: object) -> list[InspectDataURLOutputBodyRowsType0Item] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                rows_type_0 = []
                _rows_type_0 = data
                for rows_type_0_item_data in _rows_type_0:
                    rows_type_0_item = InspectDataURLOutputBodyRowsType0Item.from_dict(rows_type_0_item_data)

                    rows_type_0.append(rows_type_0_item)

                return rows_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[InspectDataURLOutputBodyRowsType0Item] | None, data)

        rows = _parse_rows(d.pop("rows"))

        schema = d.pop("$schema", UNSET)

        def _parse_rows_paths(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                rows_paths_type_0 = cast(list[str], data)

                return rows_paths_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        rows_paths = _parse_rows_paths(d.pop("rows_paths", UNSET))

        inspect_data_url_output_body = cls(
            columns=columns,
            format_=format_,
            row_count=row_count,
            rows=rows,
            schema=schema,
            rows_paths=rows_paths,
        )

        return inspect_data_url_output_body
