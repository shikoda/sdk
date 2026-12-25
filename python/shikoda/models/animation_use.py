from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.animation_use_kind import AnimationUseKind

T = TypeVar("T", bound="AnimationUse")


@_attrs_define
class AnimationUse:
    """
    Attributes:
        id (UUID):
        kind (AnimationUseKind):
        name (str):
    """

    id: UUID
    kind: AnimationUseKind
    name: str

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        kind = self.kind.value

        name = self.name

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "kind": kind,
                "name": name,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        kind = AnimationUseKind(d.pop("kind"))

        name = d.pop("name")

        animation_use = cls(
            id=id,
            kind=kind,
            name=name,
        )

        return animation_use
