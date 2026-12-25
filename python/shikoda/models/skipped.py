from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.skipped_reason import SkippedReason

T = TypeVar("T", bound="Skipped")


@_attrs_define
class Skipped:
    """
    Attributes:
        content_id (str):
        item_id (str):
        reason (SkippedReason):
    """

    content_id: str
    item_id: str
    reason: SkippedReason

    def to_dict(self) -> dict[str, Any]:
        content_id = self.content_id

        item_id = self.item_id

        reason = self.reason.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "content_id": content_id,
                "item_id": item_id,
                "reason": reason,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        content_id = d.pop("content_id")

        item_id = d.pop("item_id")

        reason = SkippedReason(d.pop("reason"))

        skipped = cls(
            content_id=content_id,
            item_id=item_id,
            reason=reason,
        )

        return skipped
