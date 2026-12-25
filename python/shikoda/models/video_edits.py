from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="VideoEdits")


@_attrs_define
class VideoEdits:
    """
    Attributes:
        end_ms (int | Unset): Where it ends, in milliseconds of the original; 0: at its end
        start_ms (int | Unset): Where it starts, in milliseconds of the original
    """

    end_ms: int | Unset = UNSET
    start_ms: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        end_ms = self.end_ms

        start_ms = self.start_ms

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if end_ms is not UNSET:
            field_dict["end_ms"] = end_ms
        if start_ms is not UNSET:
            field_dict["start_ms"] = start_ms

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        end_ms = d.pop("end_ms", UNSET)

        start_ms = d.pop("start_ms", UNSET)

        video_edits = cls(
            end_ms=end_ms,
            start_ms=start_ms,
        )

        return video_edits
