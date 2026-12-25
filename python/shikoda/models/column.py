from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.column_type import ColumnType
from ..types import UNSET, Unset

T = TypeVar("T", bound="Column")


@_attrs_define
class Column:
    """
    Attributes:
        key (str):
        type_ (ColumnType | Unset): Default text
    """

    key: str
    type_: ColumnType | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "key": key,
            }
        )
        if type_ is not UNSET:
            field_dict["type"] = type_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        key = d.pop("key")

        _type_ = d.pop("type", UNSET)
        type_: ColumnType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = ColumnType(_type_)

        column = cls(
            key=key,
            type_=type_,
        )

        return column
