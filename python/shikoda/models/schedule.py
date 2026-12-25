from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.author_ref import AuthorRef
    from ..models.schedule_slot import ScheduleSlot


T = TypeVar("T", bound="Schedule")


@_attrs_define
class Schedule:
    """
    Attributes:
        created_at (datetime.datetime):
        id (str):
        live_on (int): Screens showing a deployment of it now
        name (str):
        slots (list[ScheduleSlot] | None):
        updated_at (datetime.datetime):
        version (int):
        schema (str | Unset): A URL to the JSON Schema for this object.
        description (str | Unset):
        open_deployments (int | Unset): Its deployments that are live or still to start
        saved_by (AuthorRef | Unset):
    """

    created_at: datetime.datetime
    id: str
    live_on: int
    name: str
    slots: list[ScheduleSlot] | None
    updated_at: datetime.datetime
    version: int
    schema: str | Unset = UNSET
    description: str | Unset = UNSET
    open_deployments: int | Unset = UNSET
    saved_by: AuthorRef | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        created_at = self.created_at.isoformat()

        id = self.id

        live_on = self.live_on

        name = self.name

        slots: list[dict[str, Any]] | None
        if isinstance(self.slots, list):
            slots = []
            for slots_type_0_item_data in self.slots:
                slots_type_0_item = slots_type_0_item_data.to_dict()
                slots.append(slots_type_0_item)

        else:
            slots = self.slots

        updated_at = self.updated_at.isoformat()

        version = self.version

        schema = self.schema

        description = self.description

        open_deployments = self.open_deployments

        saved_by: dict[str, Any] | Unset = UNSET
        if not isinstance(self.saved_by, Unset):
            saved_by = self.saved_by.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "created_at": created_at,
                "id": id,
                "live_on": live_on,
                "name": name,
                "slots": slots,
                "updated_at": updated_at,
                "version": version,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if description is not UNSET:
            field_dict["description"] = description
        if open_deployments is not UNSET:
            field_dict["open_deployments"] = open_deployments
        if saved_by is not UNSET:
            field_dict["saved_by"] = saved_by

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.author_ref import AuthorRef  # noqa: PLC0415
        from ..models.schedule_slot import ScheduleSlot  # noqa: PLC0415

        d = dict(src_dict)
        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        id = d.pop("id")

        live_on = d.pop("live_on")

        name = d.pop("name")

        def _parse_slots(data: object) -> list[ScheduleSlot] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                slots_type_0 = []
                _slots_type_0 = data
                for slots_type_0_item_data in _slots_type_0:
                    slots_type_0_item = ScheduleSlot.from_dict(slots_type_0_item_data)

                    slots_type_0.append(slots_type_0_item)

                return slots_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ScheduleSlot] | None, data)

        slots = _parse_slots(d.pop("slots"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        version = d.pop("version")

        schema = d.pop("$schema", UNSET)

        description = d.pop("description", UNSET)

        open_deployments = d.pop("open_deployments", UNSET)

        _saved_by = d.pop("saved_by", UNSET)
        saved_by: AuthorRef | Unset
        if isinstance(_saved_by, Unset):
            saved_by = UNSET
        else:
            saved_by = AuthorRef.from_dict(_saved_by)

        schedule = cls(
            created_at=created_at,
            id=id,
            live_on=live_on,
            name=name,
            slots=slots,
            updated_at=updated_at,
            version=version,
            schema=schema,
            description=description,
            open_deployments=open_deployments,
            saved_by=saved_by,
        )

        return schedule
