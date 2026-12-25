from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="Sound")


@_attrs_define
class Sound:
    """
    Attributes:
        content_id (UUID):
        content_version (int | Unset): The sound's version when saved; set by the API
    """

    content_id: UUID
    content_version: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        content_id = str(self.content_id)

        content_version = self.content_version

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "content_id": content_id,
            }
        )
        if content_version is not UNSET:
            field_dict["content_version"] = content_version

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        content_id = UUID(d.pop("content_id"))

        content_version = d.pop("content_version", UNSET)

        sound = cls(
            content_id=content_id,
            content_version=content_version,
        )

        return sound
