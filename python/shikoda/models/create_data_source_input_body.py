from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.create_data_source_input_body_format import CreateDataSourceInputBodyFormat
from ..models.create_data_source_input_body_kind import CreateDataSourceInputBodyKind
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.column import Column
    from ..models.create_data_source_input_body_rows_type_0_item import CreateDataSourceInputBodyRowsType0Item


T = TypeVar("T", bound="CreateDataSourceInputBody")


@_attrs_define
class CreateDataSourceInputBody:
    """
    Attributes:
        kind (CreateDataSourceInputBodyKind):
        name (str):
        schema (str | Unset): A URL to the JSON Schema for this object.
        columns (list[Column] | None | Unset): table: its columns (default: the rows' keys)
        format_ (CreateDataSourceInputBodyFormat | Unset): url sources: auto (the default) finds it from each response
        header_name (str | Unset): A header to send with each fetch (an API key); empty: none
        header_value (str | Unset): Its value: kept sealed and never shown again
        moviik_branch (str | Unset): moviik: the branch's id (list-moviik-branches); empty: every branch
        refresh_minutes (int | Unset):
        rows (list[CreateDataSourceInputBodyRowsType0Item] | None | Unset): table: its rows, column key to value
        rows_path (str | Unset): Where the rows are in a JSON document, dotted (data.items); empty: found by itself
        sheet_id (int | Unset): sheets: the tab's id (gid, get-google-spreadsheet); default: the link's tab, else the
            first
        spreadsheet_id (str | Unset): sheets: the spreadsheet's id or link (picked in Google Picker first)
        square_location (str | Unset): square: the Square location's id (list-square-locations), for its prices and
            sold-out items; empty: the main one
        url (str | Unset): url and rss
    """

    kind: CreateDataSourceInputBodyKind
    name: str
    schema: str | Unset = UNSET
    columns: list[Column] | None | Unset = UNSET
    format_: CreateDataSourceInputBodyFormat | Unset = UNSET
    header_name: str | Unset = UNSET
    header_value: str | Unset = UNSET
    moviik_branch: str | Unset = UNSET
    refresh_minutes: int | Unset = UNSET
    rows: list[CreateDataSourceInputBodyRowsType0Item] | None | Unset = UNSET
    rows_path: str | Unset = UNSET
    sheet_id: int | Unset = UNSET
    spreadsheet_id: str | Unset = UNSET
    square_location: str | Unset = UNSET
    url: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind.value

        name = self.name

        schema = self.schema

        columns: list[dict[str, Any]] | None | Unset
        if isinstance(self.columns, Unset):
            columns = UNSET
        elif isinstance(self.columns, list):
            columns = []
            for columns_type_0_item_data in self.columns:
                columns_type_0_item = columns_type_0_item_data.to_dict()
                columns.append(columns_type_0_item)

        else:
            columns = self.columns

        format_: str | Unset = UNSET
        if not isinstance(self.format_, Unset):
            format_ = self.format_.value

        header_name = self.header_name

        header_value = self.header_value

        moviik_branch = self.moviik_branch

        refresh_minutes = self.refresh_minutes

        rows: list[dict[str, Any]] | None | Unset
        if isinstance(self.rows, Unset):
            rows = UNSET
        elif isinstance(self.rows, list):
            rows = []
            for rows_type_0_item_data in self.rows:
                rows_type_0_item = rows_type_0_item_data.to_dict()
                rows.append(rows_type_0_item)

        else:
            rows = self.rows

        rows_path = self.rows_path

        sheet_id = self.sheet_id

        spreadsheet_id = self.spreadsheet_id

        square_location = self.square_location

        url = self.url

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
                "name": name,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if columns is not UNSET:
            field_dict["columns"] = columns
        if format_ is not UNSET:
            field_dict["format"] = format_
        if header_name is not UNSET:
            field_dict["header_name"] = header_name
        if header_value is not UNSET:
            field_dict["header_value"] = header_value
        if moviik_branch is not UNSET:
            field_dict["moviik_branch"] = moviik_branch
        if refresh_minutes is not UNSET:
            field_dict["refresh_minutes"] = refresh_minutes
        if rows is not UNSET:
            field_dict["rows"] = rows
        if rows_path is not UNSET:
            field_dict["rows_path"] = rows_path
        if sheet_id is not UNSET:
            field_dict["sheet_id"] = sheet_id
        if spreadsheet_id is not UNSET:
            field_dict["spreadsheet_id"] = spreadsheet_id
        if square_location is not UNSET:
            field_dict["square_location"] = square_location
        if url is not UNSET:
            field_dict["url"] = url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.column import Column  # noqa: PLC0415
        from ..models.create_data_source_input_body_rows_type_0_item import CreateDataSourceInputBodyRowsType0Item  # noqa: PLC0415

        d = dict(src_dict)
        kind = CreateDataSourceInputBodyKind(d.pop("kind"))

        name = d.pop("name")

        schema = d.pop("$schema", UNSET)

        def _parse_columns(data: object) -> list[Column] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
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
            return cast(list[Column] | None | Unset, data)

        columns = _parse_columns(d.pop("columns", UNSET))

        _format_ = d.pop("format", UNSET)
        format_: CreateDataSourceInputBodyFormat | Unset
        if isinstance(_format_, Unset):
            format_ = UNSET
        else:
            format_ = CreateDataSourceInputBodyFormat(_format_)

        header_name = d.pop("header_name", UNSET)

        header_value = d.pop("header_value", UNSET)

        moviik_branch = d.pop("moviik_branch", UNSET)

        refresh_minutes = d.pop("refresh_minutes", UNSET)

        def _parse_rows(data: object) -> list[CreateDataSourceInputBodyRowsType0Item] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                rows_type_0 = []
                _rows_type_0 = data
                for rows_type_0_item_data in _rows_type_0:
                    rows_type_0_item = CreateDataSourceInputBodyRowsType0Item.from_dict(rows_type_0_item_data)

                    rows_type_0.append(rows_type_0_item)

                return rows_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[CreateDataSourceInputBodyRowsType0Item] | None | Unset, data)

        rows = _parse_rows(d.pop("rows", UNSET))

        rows_path = d.pop("rows_path", UNSET)

        sheet_id = d.pop("sheet_id", UNSET)

        spreadsheet_id = d.pop("spreadsheet_id", UNSET)

        square_location = d.pop("square_location", UNSET)

        url = d.pop("url", UNSET)

        create_data_source_input_body = cls(
            kind=kind,
            name=name,
            schema=schema,
            columns=columns,
            format_=format_,
            header_name=header_name,
            header_value=header_value,
            moviik_branch=moviik_branch,
            refresh_minutes=refresh_minutes,
            rows=rows,
            rows_path=rows_path,
            sheet_id=sheet_id,
            spreadsheet_id=spreadsheet_id,
            square_location=square_location,
            url=url,
        )

        return create_data_source_input_body
