from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

T = TypeVar("T", bound="WebhookRef")


@_attrs_define
class WebhookRef:
    """
    Attributes:
        active (bool):
        id (UUID):
        url (str):
    """

    active: bool
    id: UUID
    url: str

    def to_dict(self) -> dict[str, Any]:
        active = self.active

        id = str(self.id)

        url = self.url

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "active": active,
                "id": id,
                "url": url,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        active = d.pop("active")

        id = UUID(d.pop("id"))

        url = d.pop("url")

        webhook_ref = cls(
            active=active,
            id=id,
            url=url,
        )

        return webhook_ref
