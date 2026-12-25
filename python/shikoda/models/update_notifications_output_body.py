from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateNotificationsOutputBody")


@_attrs_define
class UpdateNotificationsOutputBody:
    """
    Attributes:
        count (int): How many changed
        unread (int):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    count: int
    unread: int
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        count = self.count

        unread = self.unread

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "count": count,
                "unread": unread,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        count = d.pop("count")

        unread = d.pop("unread")

        schema = d.pop("$schema", UNSET)

        update_notifications_output_body = cls(
            count=count,
            unread=unread,
            schema=schema,
        )

        return update_notifications_output_body
