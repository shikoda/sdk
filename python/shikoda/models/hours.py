from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="Hours")


@_attrs_define
class Hours:
    """
    Attributes:
        days (list[int] | None | Unset): 0 = Sunday … 6 = Saturday; none: every day
        end (str | Unset): HH:MM, excluded; before start wraps past midnight; none: until midnight
        start (str | Unset): HH:MM; none: from midnight
    """

    days: list[int] | None | Unset = UNSET
    end: str | Unset = UNSET
    start: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        days: list[int] | None | Unset
        if isinstance(self.days, Unset):
            days = UNSET
        elif isinstance(self.days, list):
            days = self.days

        else:
            days = self.days

        end = self.end

        start = self.start

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if days is not UNSET:
            field_dict["days"] = days
        if end is not UNSET:
            field_dict["end"] = end
        if start is not UNSET:
            field_dict["start"] = start

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_days(data: object) -> list[int] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                days_type_0 = cast(list[int], data)

                return days_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int] | None | Unset, data)

        days = _parse_days(d.pop("days", UNSET))

        end = d.pop("end", UNSET)

        start = d.pop("start", UNSET)

        hours = cls(
            days=days,
            end=end,
            start=start,
        )

        return hours
