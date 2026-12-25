from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.storage_row_area import StorageRowArea
from ..types import UNSET, Unset

T = TypeVar("T", bound="StorageRow")


@_attrs_define
class StorageRow:
    """
    Attributes:
        area (StorageRowArea):
        bytes_ (int):
        items (int):
        kind (str): content: image, video, rive, web, design, component; data: url, rss, table
        unused_bytes (int | Unset): Content: what those take up
        unused_items (int | Unset): Content: items nothing uses (no playlist, design, deployment, animation or brand
            kit)
    """

    area: StorageRowArea
    bytes_: int
    items: int
    kind: str
    unused_bytes: int | Unset = UNSET
    unused_items: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        area = self.area.value

        bytes_ = self.bytes_

        items = self.items

        kind = self.kind

        unused_bytes = self.unused_bytes

        unused_items = self.unused_items

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "area": area,
                "bytes": bytes_,
                "items": items,
                "kind": kind,
            }
        )
        if unused_bytes is not UNSET:
            field_dict["unused_bytes"] = unused_bytes
        if unused_items is not UNSET:
            field_dict["unused_items"] = unused_items

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        area = StorageRowArea(d.pop("area"))

        bytes_ = d.pop("bytes")

        items = d.pop("items")

        kind = d.pop("kind")

        unused_bytes = d.pop("unused_bytes", UNSET)

        unused_items = d.pop("unused_items", UNSET)

        storage_row = cls(
            area=area,
            bytes_=bytes_,
            items=items,
            kind=kind,
            unused_bytes=unused_bytes,
            unused_items=unused_items,
        )

        return storage_row
