from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.content_use_kind import ContentUseKind

T = TypeVar("T", bound="ContentUse")


@_attrs_define
class ContentUse:
    """
    Attributes:
        count (int): How many times it uses the content
        id (UUID):
        kind (ContentUseKind): What uses it
        name (str):
        path (str): Its page in the app, after /<organization id>
    """

    count: int
    id: UUID
    kind: ContentUseKind
    name: str
    path: str

    def to_dict(self) -> dict[str, Any]:
        count = self.count

        id = str(self.id)

        kind = self.kind.value

        name = self.name

        path = self.path

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "count": count,
                "id": id,
                "kind": kind,
                "name": name,
                "path": path,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        count = d.pop("count")

        id = UUID(d.pop("id"))

        kind = ContentUseKind(d.pop("kind"))

        name = d.pop("name")

        path = d.pop("path")

        content_use = cls(
            count=count,
            id=id,
            kind=kind,
            name=name,
            path=path,
        )

        return content_use
