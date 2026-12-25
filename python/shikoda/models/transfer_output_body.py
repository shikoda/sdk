from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.transfer_day import TransferDay
    from ..models.transfer_item import TransferItem


T = TypeVar("T", bound="TransferOutputBody")


@_attrs_define
class TransferOutputBody:
    """
    Attributes:
        days (list[TransferDay] | None):
        top (list[TransferItem] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
        counted_since (datetime.datetime | Unset):
    """

    days: list[TransferDay] | None
    top: list[TransferItem] | None
    schema: str | Unset = UNSET
    counted_since: datetime.datetime | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        days: list[dict[str, Any]] | None
        if isinstance(self.days, list):
            days = []
            for days_type_0_item_data in self.days:
                days_type_0_item = days_type_0_item_data.to_dict()
                days.append(days_type_0_item)

        else:
            days = self.days

        top: list[dict[str, Any]] | None
        if isinstance(self.top, list):
            top = []
            for top_type_0_item_data in self.top:
                top_type_0_item = top_type_0_item_data.to_dict()
                top.append(top_type_0_item)

        else:
            top = self.top

        schema = self.schema

        counted_since: str | Unset = UNSET
        if not isinstance(self.counted_since, Unset):
            counted_since = self.counted_since.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "days": days,
                "top": top,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if counted_since is not UNSET:
            field_dict["counted_since"] = counted_since

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.transfer_day import TransferDay  # noqa: PLC0415
        from ..models.transfer_item import TransferItem  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_days(data: object) -> list[TransferDay] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                days_type_0 = []
                _days_type_0 = data
                for days_type_0_item_data in _days_type_0:
                    days_type_0_item = TransferDay.from_dict(days_type_0_item_data)

                    days_type_0.append(days_type_0_item)

                return days_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[TransferDay] | None, data)

        days = _parse_days(d.pop("days"))

        def _parse_top(data: object) -> list[TransferItem] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                top_type_0 = []
                _top_type_0 = data
                for top_type_0_item_data in _top_type_0:
                    top_type_0_item = TransferItem.from_dict(top_type_0_item_data)

                    top_type_0.append(top_type_0_item)

                return top_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[TransferItem] | None, data)

        top = _parse_top(d.pop("top"))

        schema = d.pop("$schema", UNSET)

        _counted_since = d.pop("counted_since", UNSET)
        counted_since: datetime.datetime | Unset
        if isinstance(_counted_since, Unset):
            counted_since = UNSET
        else:
            counted_since = datetime.datetime.fromisoformat(_counted_since)

        transfer_output_body = cls(
            days=days,
            top=top,
            schema=schema,
            counted_since=counted_since,
        )

        return transfer_output_body
