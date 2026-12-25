from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.play_name import PlayName
    from ..models.qr_code_info import QRCodeInfo
    from ..models.qr_scan_row import QRScanRow


T = TypeVar("T", bound="QRScansOutputBody")


@_attrs_define
class QRScansOutputBody:
    """
    Attributes:
        codes (list[QRCodeInfo] | None):
        rows (list[QRScanRow] | None):
        screens (list[PlayName] | None): Names of the screens in rows
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    codes: list[QRCodeInfo] | None
    rows: list[QRScanRow] | None
    screens: list[PlayName] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        codes: list[dict[str, Any]] | None
        if isinstance(self.codes, list):
            codes = []
            for codes_type_0_item_data in self.codes:
                codes_type_0_item = codes_type_0_item_data.to_dict()
                codes.append(codes_type_0_item)

        else:
            codes = self.codes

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
                "codes": codes,
                "rows": rows,
                "screens": screens,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.play_name import PlayName  # noqa: PLC0415
        from ..models.qr_code_info import QRCodeInfo  # noqa: PLC0415
        from ..models.qr_scan_row import QRScanRow  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_codes(data: object) -> list[QRCodeInfo] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                codes_type_0 = []
                _codes_type_0 = data
                for codes_type_0_item_data in _codes_type_0:
                    codes_type_0_item = QRCodeInfo.from_dict(codes_type_0_item_data)

                    codes_type_0.append(codes_type_0_item)

                return codes_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[QRCodeInfo] | None, data)

        codes = _parse_codes(d.pop("codes"))

        def _parse_rows(data: object) -> list[QRScanRow] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                rows_type_0 = []
                _rows_type_0 = data
                for rows_type_0_item_data in _rows_type_0:
                    rows_type_0_item = QRScanRow.from_dict(rows_type_0_item_data)

                    rows_type_0.append(rows_type_0_item)

                return rows_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[QRScanRow] | None, data)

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

        qr_scans_output_body = cls(
            codes=codes,
            rows=rows,
            screens=screens,
            schema=schema,
        )

        return qr_scans_output_body
