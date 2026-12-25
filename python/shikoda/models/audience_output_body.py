from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.audience_row import AudienceRow
    from ..models.play_name import PlayName


T = TypeVar("T", bound="AudienceOutputBody")


@_attrs_define
class AudienceOutputBody:
    """
    Attributes:
        content (list[PlayName] | None): Names of the content in rows
        rows (list[AudienceRow] | None):
        screens (list[PlayName] | None): Names of the screens in rows
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    content: list[PlayName] | None
    rows: list[AudienceRow] | None
    screens: list[PlayName] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        content: list[dict[str, Any]] | None
        if isinstance(self.content, list):
            content = []
            for content_type_0_item_data in self.content:
                content_type_0_item = content_type_0_item_data.to_dict()
                content.append(content_type_0_item)

        else:
            content = self.content

        rows: list[dict[str, Any]] | None
        if isinstance(self.rows, list):
            rows = []
            for rows_type_0_item_data in self.rows:
                rows_type_0_item = rows_type_0_item_data.to_dict()
                rows.append(rows_type_0_item)

        else:
            rows = self.rows

        screens: list[dict[str, Any]] | None
        if isinstance(self.screens, list):
            screens = []
            for screens_type_0_item_data in self.screens:
                screens_type_0_item = screens_type_0_item_data.to_dict()
                screens.append(screens_type_0_item)

        else:
            screens = self.screens

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "content": content,
                "rows": rows,
                "screens": screens,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.audience_row import AudienceRow  # noqa: PLC0415
        from ..models.play_name import PlayName  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_content(data: object) -> list[PlayName] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                content_type_0 = []
                _content_type_0 = data
                for content_type_0_item_data in _content_type_0:
                    content_type_0_item = PlayName.from_dict(content_type_0_item_data)

                    content_type_0.append(content_type_0_item)

                return content_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[PlayName] | None, data)

        content = _parse_content(d.pop("content"))

        def _parse_rows(data: object) -> list[AudienceRow] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                rows_type_0 = []
                _rows_type_0 = data
                for rows_type_0_item_data in _rows_type_0:
                    rows_type_0_item = AudienceRow.from_dict(rows_type_0_item_data)

                    rows_type_0.append(rows_type_0_item)

                return rows_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[AudienceRow] | None, data)

        rows = _parse_rows(d.pop("rows"))

        def _parse_screens(data: object) -> list[PlayName] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                screens_type_0 = []
                _screens_type_0 = data
                for screens_type_0_item_data in _screens_type_0:
                    screens_type_0_item = PlayName.from_dict(screens_type_0_item_data)

                    screens_type_0.append(screens_type_0_item)

                return screens_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[PlayName] | None, data)

        screens = _parse_screens(d.pop("screens"))

        schema = d.pop("$schema", UNSET)

        audience_output_body = cls(
            content=content,
            rows=rows,
            screens=screens,
            schema=schema,
        )

        return audience_output_body
