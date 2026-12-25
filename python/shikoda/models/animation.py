from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.animation_use import AnimationUse


T = TypeVar("T", bound="Animation")


@_attrs_define
class Animation:
    """
    Attributes:
        created_at (datetime.datetime):
        document (Any): The design schema's $defs/animation: {version: 1, targets?, nodes, edges}
        id (UUID):
        name (str):
        updated_at (datetime.datetime):
        used_by (list[AnimationUse] | None): The designs and components with a layer that plays it, by name
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    created_at: datetime.datetime
    document: Any
    id: UUID
    name: str
    updated_at: datetime.datetime
    used_by: list[AnimationUse] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        created_at = self.created_at.isoformat()

        document = self.document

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
                "created_at": created_at,
                "document": document,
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
        from ..models.animation_use import AnimationUse  # noqa: PLC0415

        d = dict(src_dict)
        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        document = d.pop("document")

        id = UUID(d.pop("id"))

        name = d.pop("name")

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        def _parse_used_by(data: object) -> list[AnimationUse] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                used_by_type_0 = []
                _used_by_type_0 = data
                for used_by_type_0_item_data in _used_by_type_0:
                    used_by_type_0_item = AnimationUse.from_dict(used_by_type_0_item_data)

                    used_by_type_0.append(used_by_type_0_item)

                return used_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[AnimationUse] | None, data)

        used_by = _parse_used_by(d.pop("used_by"))

        schema = d.pop("$schema", UNSET)

        animation = cls(
            created_at=created_at,
            document=document,
            id=id,
            name=name,
            updated_at=updated_at,
            used_by=used_by,
            schema=schema,
        )

        return animation
