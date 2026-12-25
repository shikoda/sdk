from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.plan_segment import PlanSegment


T = TypeVar("T", bound="PlanOutputBody")


@_attrs_define
class PlanOutputBody:
    """
    Attributes:
        from_ (datetime.datetime):
        segments (list[PlanSegment] | None):
        until (datetime.datetime):
        schema (str | Unset): A URL to the JSON Schema for this object.
        time_zone (str | Unset): The screen's location's, which schedules run in
    """

    from_: datetime.datetime
    segments: list[PlanSegment] | None
    until: datetime.datetime
    schema: str | Unset = UNSET
    time_zone: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from_ = self.from_.isoformat()

        segments: list[dict[str, Any]] | None
        if isinstance(self.segments, list):
            segments = []
            for segments_type_0_item_data in self.segments:
                segments_type_0_item = segments_type_0_item_data.to_dict()
                segments.append(segments_type_0_item)

        else:
            segments = self.segments

        until = self.until.isoformat()

        schema = self.schema

        time_zone = self.time_zone

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "from": from_,
                "segments": segments,
                "until": until,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if time_zone is not UNSET:
            field_dict["time_zone"] = time_zone

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.plan_segment import PlanSegment  # noqa: PLC0415

        d = dict(src_dict)
        from_ = datetime.datetime.fromisoformat(d.pop("from"))

        def _parse_segments(data: object) -> list[PlanSegment] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                segments_type_0 = []
                _segments_type_0 = data
                for segments_type_0_item_data in _segments_type_0:
                    segments_type_0_item = PlanSegment.from_dict(segments_type_0_item_data)

                    segments_type_0.append(segments_type_0_item)

                return segments_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[PlanSegment] | None, data)

        segments = _parse_segments(d.pop("segments"))

        until = datetime.datetime.fromisoformat(d.pop("until"))

        schema = d.pop("$schema", UNSET)

        time_zone = d.pop("time_zone", UNSET)

        plan_output_body = cls(
            from_=from_,
            segments=segments,
            until=until,
            schema=schema,
            time_zone=time_zone,
        )

        return plan_output_body
