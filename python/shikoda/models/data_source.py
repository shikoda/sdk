from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..models.data_source_format import DataSourceFormat
from ..models.data_source_kind import DataSourceKind
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.column import Column
    from ..models.data_source_rows_type_0_item import DataSourceRowsType0Item


T = TypeVar("T", bound="DataSource")


@_attrs_define
class DataSource:
    """
    Attributes:
        columns (list[Column] | None):
        created_at (datetime.datetime):
        id (UUID):
        kind (DataSourceKind):
        name (str):
        organization_id (UUID):
        row_count (int):
        updated_at (datetime.datetime):
        schema (str | Unset): A URL to the JSON Schema for this object.
        error (str | Unset):
        fetched_at (datetime.datetime | Unset):
        format_ (DataSourceFormat | Unset): url sources; absent: found from each response
        header_name (str | Unset): A header sent with each fetch; its value is never shown
        moviik_branch (str | Unset): moviik sources: the branch's id (list-moviik-branches); absent: every branch
        read_as (UUID | Unset): sheets: whose linked Google account reads it
        refresh_minutes (int | Unset): url and rss: how often it's fetched
        rows (list[DataSourceRowsType0Item] | None | Unset): get-data-source only
        rows_path (str | Unset): Where the rows are in a JSON document, dotted
        sheet (str | Unset): sheets: the tab's name when last chosen
        sheet_id (int | Unset): sheets: the tab's id (gid), which stays when it's renamed
        spreadsheet (str | Unset): sheets: its name when last chosen
        spreadsheet_id (str | Unset): sheets sources: the Google spreadsheet's id
        square_location (str | Unset): square sources: the Square location's id (list-square-locations); absent: the
            main one
        unavailable_since (datetime.datetime | Unset):
        url (str | Unset):
    """

    columns: list[Column] | None
    created_at: datetime.datetime
    id: UUID
    kind: DataSourceKind
    name: str
    organization_id: UUID
    row_count: int
    updated_at: datetime.datetime
    schema: str | Unset = UNSET
    error: str | Unset = UNSET
    fetched_at: datetime.datetime | Unset = UNSET
    format_: DataSourceFormat | Unset = UNSET
    header_name: str | Unset = UNSET
    moviik_branch: str | Unset = UNSET
    read_as: UUID | Unset = UNSET
    refresh_minutes: int | Unset = UNSET
    rows: list[DataSourceRowsType0Item] | None | Unset = UNSET
    rows_path: str | Unset = UNSET
    sheet: str | Unset = UNSET
    sheet_id: int | Unset = UNSET
    spreadsheet: str | Unset = UNSET
    spreadsheet_id: str | Unset = UNSET
    square_location: str | Unset = UNSET
    unavailable_since: datetime.datetime | Unset = UNSET
    url: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        columns: list[dict[str, Any]] | None
        if isinstance(self.columns, list):
            columns = []
            for columns_type_0_item_data in self.columns:
                columns_type_0_item = columns_type_0_item_data.to_dict()
                columns.append(columns_type_0_item)

        else:
            columns = self.columns

        created_at = self.created_at.isoformat()

        id = str(self.id)

        kind = self.kind.value

        name = self.name

        organization_id = str(self.organization_id)

        row_count = self.row_count

        updated_at = self.updated_at.isoformat()

        schema = self.schema

        error = self.error

        fetched_at: str | Unset = UNSET
        if not isinstance(self.fetched_at, Unset):
            fetched_at = self.fetched_at.isoformat()

        format_: str | Unset = UNSET
        if not isinstance(self.format_, Unset):
            format_ = self.format_.value

        header_name = self.header_name

        moviik_branch = self.moviik_branch

        read_as: str | Unset = UNSET
        if not isinstance(self.read_as, Unset):
            read_as = str(self.read_as)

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

        sheet = self.sheet

        sheet_id = self.sheet_id

        spreadsheet = self.spreadsheet

        spreadsheet_id = self.spreadsheet_id

        square_location = self.square_location

        unavailable_since: str | Unset = UNSET
        if not isinstance(self.unavailable_since, Unset):
            unavailable_since = self.unavailable_since.isoformat()

        url = self.url

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "columns": columns,
                "created_at": created_at,
                "id": id,
                "kind": kind,
                "name": name,
                "organization_id": organization_id,
                "row_count": row_count,
                "updated_at": updated_at,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if error is not UNSET:
            field_dict["error"] = error
        if fetched_at is not UNSET:
            field_dict["fetched_at"] = fetched_at
        if format_ is not UNSET:
            field_dict["format"] = format_
        if header_name is not UNSET:
            field_dict["header_name"] = header_name
        if moviik_branch is not UNSET:
            field_dict["moviik_branch"] = moviik_branch
        if read_as is not UNSET:
            field_dict["read_as"] = read_as
        if refresh_minutes is not UNSET:
            field_dict["refresh_minutes"] = refresh_minutes
        if rows is not UNSET:
            field_dict["rows"] = rows
        if rows_path is not UNSET:
            field_dict["rows_path"] = rows_path
        if sheet is not UNSET:
            field_dict["sheet"] = sheet
        if sheet_id is not UNSET:
            field_dict["sheet_id"] = sheet_id
        if spreadsheet is not UNSET:
            field_dict["spreadsheet"] = spreadsheet
        if spreadsheet_id is not UNSET:
            field_dict["spreadsheet_id"] = spreadsheet_id
        if square_location is not UNSET:
            field_dict["square_location"] = square_location
        if unavailable_since is not UNSET:
            field_dict["unavailable_since"] = unavailable_since
        if url is not UNSET:
            field_dict["url"] = url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.column import Column  # noqa: PLC0415
        from ..models.data_source_rows_type_0_item import DataSourceRowsType0Item  # noqa: PLC0415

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

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        id = UUID(d.pop("id"))

        kind = DataSourceKind(d.pop("kind"))

        name = d.pop("name")

        organization_id = UUID(d.pop("organization_id"))

        row_count = d.pop("row_count")

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        schema = d.pop("$schema", UNSET)

        error = d.pop("error", UNSET)

        _fetched_at = d.pop("fetched_at", UNSET)
        fetched_at: datetime.datetime | Unset
        if isinstance(_fetched_at, Unset):
            fetched_at = UNSET
        else:
            fetched_at = datetime.datetime.fromisoformat(_fetched_at)

        _format_ = d.pop("format", UNSET)
        format_: DataSourceFormat | Unset
        if isinstance(_format_, Unset):
            format_ = UNSET
        else:
            format_ = DataSourceFormat(_format_)

        header_name = d.pop("header_name", UNSET)

        moviik_branch = d.pop("moviik_branch", UNSET)

        _read_as = d.pop("read_as", UNSET)
        read_as: UUID | Unset
        if isinstance(_read_as, Unset):
            read_as = UNSET
        else:
            read_as = UUID(_read_as)

        refresh_minutes = d.pop("refresh_minutes", UNSET)

        def _parse_rows(data: object) -> list[DataSourceRowsType0Item] | None | Unset:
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
                    rows_type_0_item = DataSourceRowsType0Item.from_dict(rows_type_0_item_data)

                    rows_type_0.append(rows_type_0_item)

                return rows_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[DataSourceRowsType0Item] | None | Unset, data)

        rows = _parse_rows(d.pop("rows", UNSET))

        rows_path = d.pop("rows_path", UNSET)

        sheet = d.pop("sheet", UNSET)

        sheet_id = d.pop("sheet_id", UNSET)

        spreadsheet = d.pop("spreadsheet", UNSET)

        spreadsheet_id = d.pop("spreadsheet_id", UNSET)

        square_location = d.pop("square_location", UNSET)

        _unavailable_since = d.pop("unavailable_since", UNSET)
        unavailable_since: datetime.datetime | Unset
        if isinstance(_unavailable_since, Unset):
            unavailable_since = UNSET
        else:
            unavailable_since = datetime.datetime.fromisoformat(_unavailable_since)

        url = d.pop("url", UNSET)

        data_source = cls(
            columns=columns,
            created_at=created_at,
            id=id,
            kind=kind,
            name=name,
            organization_id=organization_id,
            row_count=row_count,
            updated_at=updated_at,
            schema=schema,
            error=error,
            fetched_at=fetched_at,
            format_=format_,
            header_name=header_name,
            moviik_branch=moviik_branch,
            read_as=read_as,
            refresh_minutes=refresh_minutes,
            rows=rows,
            rows_path=rows_path,
            sheet=sheet,
            sheet_id=sheet_id,
            spreadsheet=spreadsheet,
            spreadsheet_id=spreadsheet_id,
            square_location=square_location,
            unavailable_since=unavailable_since,
            url=url,
        )

        return data_source
