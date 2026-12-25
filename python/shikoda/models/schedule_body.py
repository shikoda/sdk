from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.slot import Slot


T = TypeVar("T", bound="ScheduleBody")


@_attrs_define
class ScheduleBody:
    """
    Attributes:
        schema (str | Unset): A URL to the JSON Schema for this object.
        base_version (int | Unset): update-schedule: the version you changed; 409 when there's a newer one
        description (str | Unset):
        name (str | Unset):
        slots (list[Slot] | Unset): The whole list, in order: the first that covers a moment wins
    """

    schema: str | Unset = UNSET
    base_version: int | Unset = UNSET
    description: str | Unset = UNSET
    name: str | Unset = UNSET
    slots: list[Slot] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        schema = self.schema

        base_version = self.base_version

        description = self.description

        name = self.name

        slots: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.slots, Unset):
            slots = []
            for slots_item_data in self.slots:
                slots_item = slots_item_data.to_dict()
                slots.append(slots_item)

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if base_version is not UNSET:
            field_dict["base_version"] = base_version
        if description is not UNSET:
            field_dict["description"] = description
        if name is not UNSET:
            field_dict["name"] = name
        if slots is not UNSET:
            field_dict["slots"] = slots

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.slot import Slot  # noqa: PLC0415

        d = dict(src_dict)
        schema = d.pop("$schema", UNSET)

        base_version = d.pop("base_version", UNSET)

        description = d.pop("description", UNSET)

        name = d.pop("name", UNSET)

        _slots = d.pop("slots", UNSET)
        slots: list[Slot] | Unset = UNSET
        if _slots is not UNSET:
            slots = []
            for slots_item_data in _slots:
                slots_item = Slot.from_dict(slots_item_data)

                slots.append(slots_item)

        schedule_body = cls(
            schema=schema,
            base_version=base_version,
            description=description,
            name=name,
            slots=slots,
        )

        return schedule_body
