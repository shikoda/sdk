from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.schedule import Schedule


T = TypeVar("T", bound="ListSchedulesOutputBody")


@_attrs_define
class ListSchedulesOutputBody:
    """
    Attributes:
        schedules (list[Schedule] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    schedules: list[Schedule] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        schedules: list[dict[str, Any]] | None
        if isinstance(self.schedules, list):
            schedules = []
            for schedules_type_0_item_data in self.schedules:
                schedules_type_0_item = schedules_type_0_item_data.to_dict()
                schedules.append(schedules_type_0_item)

        else:
            schedules = self.schedules

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "schedules": schedules,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.schedule import Schedule  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_schedules(data: object) -> list[Schedule] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                schedules_type_0 = []
                _schedules_type_0 = data
                for schedules_type_0_item_data in _schedules_type_0:
                    schedules_type_0_item = Schedule.from_dict(schedules_type_0_item_data)

                    schedules_type_0.append(schedules_type_0_item)

                return schedules_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[Schedule] | None, data)

        schedules = _parse_schedules(d.pop("schedules"))

        schema = d.pop("$schema", UNSET)

        list_schedules_output_body = cls(
            schedules=schedules,
            schema=schema,
        )

        return list_schedules_output_body
