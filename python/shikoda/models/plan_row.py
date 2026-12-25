from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..models.plan_row_kind import PlanRowKind
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.plan_segment import PlanSegment


T = TypeVar("T", bound="PlanRow")


@_attrs_define
class PlanRow:
    """
    Attributes:
        id (str):
        kind (PlanRowKind):
        name (str):
        screens (int): How many screens show it (a wall's)
        segments (list[PlanSegment] | None):
        location_id (UUID | Unset):
    """

    id: str
    kind: PlanRowKind
    name: str
    screens: int
    segments: list[PlanSegment] | None
    location_id: UUID | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        kind = self.kind.value

        name = self.name

        screens = self.screens

        segments: list[dict[str, Any]] | None
        if isinstance(self.segments, list):
            segments = []
            for segments_type_0_item_data in self.segments:
                segments_type_0_item = segments_type_0_item_data.to_dict()
                segments.append(segments_type_0_item)

        else:
            segments = self.segments

        location_id: str | Unset = UNSET
        if not isinstance(self.location_id, Unset):
            location_id = str(self.location_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "kind": kind,
                "name": name,
                "screens": screens,
                "segments": segments,
            }
        )
        if location_id is not UNSET:
            field_dict["location_id"] = location_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.plan_segment import PlanSegment  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        kind = PlanRowKind(d.pop("kind"))

        name = d.pop("name")

        screens = d.pop("screens")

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

        _location_id = d.pop("location_id", UNSET)
        location_id: UUID | Unset
        if isinstance(_location_id, Unset):
            location_id = UNSET
        else:
            location_id = UUID(_location_id)

        plan_row = cls(
            id=id,
            kind=kind,
            name=name,
            screens=screens,
            segments=segments,
            location_id=location_id,
        )

        return plan_row
