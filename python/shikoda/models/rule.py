from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.condition import Condition
    from ..models.organization_ref import OrganizationRef


T = TypeVar("T", bound="Rule")


@_attrs_define
class Rule:
    """
    Attributes:
        conditions (list[Condition] | None): All must hold
        created_at (datetime.datetime):
        id (UUID):
        name (str):
        updated_at (datetime.datetime):
        used_by (list[OrganizationRef] | None): The flows (playlists of kind graph) with an edge that names it, by name
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    conditions: list[Condition] | None
    created_at: datetime.datetime
    id: UUID
    name: str
    updated_at: datetime.datetime
    used_by: list[OrganizationRef] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        conditions: list[dict[str, Any]] | None
        if isinstance(self.conditions, list):
            conditions = []
            for conditions_type_0_item_data in self.conditions:
                conditions_type_0_item = conditions_type_0_item_data.to_dict()
                conditions.append(conditions_type_0_item)

        else:
            conditions = self.conditions

        created_at = self.created_at.isoformat()

        id = str(self.id)

        name = self.name

        updated_at = self.updated_at.isoformat()

        used_by: list[dict[str, Any]] | None
        if isinstance(self.used_by, list):
            used_by = []
            for used_by_type_0_item_data in self.used_by:
                used_by_type_0_item = used_by_type_0_item_data.to_dict()
                used_by.append(used_by_type_0_item)

        else:
            used_by = self.used_by

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "conditions": conditions,
                "created_at": created_at,
                "id": id,
                "name": name,
                "updated_at": updated_at,
                "used_by": used_by,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.condition import Condition  # noqa: PLC0415
        from ..models.organization_ref import OrganizationRef  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_conditions(data: object) -> list[Condition] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                conditions_type_0 = []
                _conditions_type_0 = data
                for conditions_type_0_item_data in _conditions_type_0:
                    conditions_type_0_item = Condition.from_dict(conditions_type_0_item_data)

                    conditions_type_0.append(conditions_type_0_item)

                return conditions_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[Condition] | None, data)

        conditions = _parse_conditions(d.pop("conditions"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        id = UUID(d.pop("id"))

        name = d.pop("name")

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        def _parse_used_by(data: object) -> list[OrganizationRef] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                used_by_type_0 = []
                _used_by_type_0 = data
                for used_by_type_0_item_data in _used_by_type_0:
                    used_by_type_0_item = OrganizationRef.from_dict(used_by_type_0_item_data)

                    used_by_type_0.append(used_by_type_0_item)

                return used_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[OrganizationRef] | None, data)

        used_by = _parse_used_by(d.pop("used_by"))

        schema = d.pop("$schema", UNSET)

        rule = cls(
            conditions=conditions,
            created_at=created_at,
            id=id,
            name=name,
            updated_at=updated_at,
            used_by=used_by,
            schema=schema,
        )

        return rule
