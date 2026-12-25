from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="RowKey")


@_attrs_define
class RowKey:
    """
    Attributes:
        column (str): The column that identifies rows
        value (str): Its value in the row
    """

    column: str
    value: str

    def to_dict(self) -> dict[str, Any]:
        column = self.column

        value = self.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "column": column,
                "value": value,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        column = d.pop("column")

        value = d.pop("value")

        row_key = cls(
            column=column,
            value=value,
        )

        return row_key
