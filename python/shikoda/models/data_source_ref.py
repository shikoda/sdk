from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="DataSourceRef")


@_attrs_define
class DataSourceRef:
    """
    Attributes:
        id (UUID):
        name (str):
        error (str | Unset): Why it can't be read, while it can't
    """

    id: UUID
    name: str
    error: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        name = self.name

        error = self.error

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "name": name,
            }
        )
        if error is not UNSET:
            field_dict["error"] = error

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        name = d.pop("name")

        error = d.pop("error", UNSET)

        data_source_ref = cls(
            id=id,
            name=name,
            error=error,
        )

        return data_source_ref
