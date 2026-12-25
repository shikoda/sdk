from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.content_ref_kind import ContentRefKind
from ..models.content_ref_status import ContentRefStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="ContentRef")


@_attrs_define
class ContentRef:
    """
    Attributes:
        id (UUID):
        kind (ContentRefKind):
        name (str):
        status (ContentRefStatus):
        error (str | Unset):
        thumbnail_url (str | Unset):
    """

    id: UUID
    kind: ContentRefKind
    name: str
    status: ContentRefStatus
    error: str | Unset = UNSET
    thumbnail_url: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        kind = self.kind.value

        name = self.name

        status = self.status.value

        error = self.error

        thumbnail_url = self.thumbnail_url

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "kind": kind,
                "name": name,
                "status": status,
            }
        )
        if error is not UNSET:
            field_dict["error"] = error
        if thumbnail_url is not UNSET:
            field_dict["thumbnail_url"] = thumbnail_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        kind = ContentRefKind(d.pop("kind"))

        name = d.pop("name")

        status = ContentRefStatus(d.pop("status"))

        error = d.pop("error", UNSET)

        thumbnail_url = d.pop("thumbnail_url", UNSET)

        content_ref = cls(
            id=id,
            kind=kind,
            name=name,
            status=status,
            error=error,
            thumbnail_url=thumbnail_url,
        )

        return content_ref
