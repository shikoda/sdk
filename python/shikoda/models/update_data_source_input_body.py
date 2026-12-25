from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.update_data_source_input_body_format import UpdateDataSourceInputBodyFormat
from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateDataSourceInputBody")


@_attrs_define
class UpdateDataSourceInputBody:
    """
    Attributes:
        schema (str | Unset): A URL to the JSON Schema for this object.
        format_ (UpdateDataSourceInputBodyFormat | Unset): url sources: auto (the default) finds it from each response
        header_name (str | Unset): A header to send with each fetch (an API key); empty: none
        header_value (str | Unset): Its value: kept sealed and never shown again
        moviik_branch (str | Unset): moviik: the branch's id (list-moviik-branches); empty: every branch
        name (str | Unset):
        refresh_minutes (int | Unset):
        rows_path (str | Unset): Where the rows are in a JSON document, dotted (data.items); empty: found by itself
        sheet_id (int | Unset): sheets: the tab's id (gid, get-google-spreadsheet); default: the link's tab, else the
            first
        spreadsheet_id (str | Unset): sheets: the spreadsheet's id or link (picked in Google Picker first)
        square_location (str | Unset): square: the Square location's id (list-square-locations), for its prices and
            sold-out items; empty: the main one
        url (str | Unset): url and rss
    """

    schema: str | Unset = UNSET
    format_: UpdateDataSourceInputBodyFormat | Unset = UNSET
    header_name: str | Unset = UNSET
    header_value: str | Unset = UNSET
    moviik_branch: str | Unset = UNSET
    name: str | Unset = UNSET
    refresh_minutes: int | Unset = UNSET
    rows_path: str | Unset = UNSET
    sheet_id: int | Unset = UNSET
    spreadsheet_id: str | Unset = UNSET
    square_location: str | Unset = UNSET
    url: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        schema = self.schema

        format_: str | Unset = UNSET
        if not isinstance(self.format_, Unset):
            format_ = self.format_.value

        header_name = self.header_name

        header_value = self.header_value

        moviik_branch = self.moviik_branch

        name = self.name

        refresh_minutes = self.refresh_minutes

        rows_path = self.rows_path

        sheet_id = self.sheet_id

        spreadsheet_id = self.spreadsheet_id

        square_location = self.square_location

        url = self.url

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if format_ is not UNSET:
            field_dict["format"] = format_
        if header_name is not UNSET:
            field_dict["header_name"] = header_name
        if header_value is not UNSET:
            field_dict["header_value"] = header_value
        if moviik_branch is not UNSET:
            field_dict["moviik_branch"] = moviik_branch
        if name is not UNSET:
            field_dict["name"] = name
        if refresh_minutes is not UNSET:
            field_dict["refresh_minutes"] = refresh_minutes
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
        d = dict(src_dict)
        schema = d.pop("$schema", UNSET)

        _format_ = d.pop("format", UNSET)
        format_: UpdateDataSourceInputBodyFormat | Unset
        if isinstance(_format_, Unset):
            format_ = UNSET
        else:
            format_ = UpdateDataSourceInputBodyFormat(_format_)

        header_name = d.pop("header_name", UNSET)

        header_value = d.pop("header_value", UNSET)

        moviik_branch = d.pop("moviik_branch", UNSET)

        name = d.pop("name", UNSET)

        refresh_minutes = d.pop("refresh_minutes", UNSET)

        rows_path = d.pop("rows_path", UNSET)

        sheet_id = d.pop("sheet_id", UNSET)

        spreadsheet_id = d.pop("spreadsheet_id", UNSET)

        square_location = d.pop("square_location", UNSET)

        url = d.pop("url", UNSET)

        update_data_source_input_body = cls(
            schema=schema,
            format_=format_,
            header_name=header_name,
            header_value=header_value,
            moviik_branch=moviik_branch,
            name=name,
            refresh_minutes=refresh_minutes,
            rows_path=rows_path,
            sheet_id=sheet_id,
            spreadsheet_id=spreadsheet_id,
            square_location=square_location,
            url=url,
        )

        return update_data_source_input_body
