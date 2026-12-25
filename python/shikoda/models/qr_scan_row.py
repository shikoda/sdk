from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="QRScanRow")


@_attrs_define
class QRScanRow:
    """
    Attributes:
        key (str): code: the code; screen: its id ("": scanned off a screen); day: YYYY-MM-DD; total: empty
        scans (int):
    """

    key: str
    scans: int

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        scans = self.scans

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "key": key,
                "scans": scans,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        key = d.pop("key")

        scans = d.pop("scans")

        qr_scan_row = cls(
            key=key,
            scans=scans,
        )

        return qr_scan_row
