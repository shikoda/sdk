from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="AuditActionCount")


@_attrs_define
class AuditActionCount:
    """
    Attributes:
        count (int):
        group (str):
        key (str):
        label (str):
    """

    count: int
    group: str
    key: str
    label: str

    def to_dict(self) -> dict[str, Any]:
        count = self.count

        group = self.group

        key = self.key

        label = self.label

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "count": count,
                "group": group,
                "key": key,
                "label": label,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        count = d.pop("count")

        group = d.pop("group")

        key = d.pop("key")

        label = d.pop("label")

        audit_action_count = cls(
            count=count,
            group=group,
            key=key,
            label=label,
        )

        return audit_action_count
