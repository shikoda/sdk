from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="AudienceRow")


@_attrs_define
class AudienceRow:
    """
    Attributes:
        counted_ms (int): How long sensors were counting; by content or screen: how long it was on while they were
        in_ (int): People counted coming in; by content or screen: while it was on (an estimate)
        key (str): day: YYYY-MM-DD; weekday_hour: 0 (Monday)–6; location, sensor, content, screen: its id (content
            empty: not known); total: empty
        out (int): People counted going out; by content or screen: 0
        key2 (str | Unset): weekday_hour: the hour (0–23)
    """

    counted_ms: int
    in_: int
    key: str
    out: int
    key2: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        counted_ms = self.counted_ms

        in_ = self.in_

        key = self.key

        out = self.out

        key2 = self.key2

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "counted_ms": counted_ms,
                "in": in_,
                "key": key,
                "out": out,
            }
        )
        if key2 is not UNSET:
            field_dict["key2"] = key2

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        counted_ms = d.pop("counted_ms")

        in_ = d.pop("in")

        key = d.pop("key")

        out = d.pop("out")

        key2 = d.pop("key2", UNSET)

        audience_row = cls(
            counted_ms=counted_ms,
            in_=in_,
            key=key,
            out=out,
            key2=key2,
        )

        return audience_row
