from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="TransferItem")


@_attrs_define
class TransferItem:
    """
    Attributes:
        bytes_ (int):
        deleted (bool):
        id (str):
        kind (str):
        name (str):
        requests (int):
    """

    bytes_: int
    deleted: bool
    id: str
    kind: str
    name: str
    requests: int

    def to_dict(self) -> dict[str, Any]:
        bytes_ = self.bytes_

        deleted = self.deleted

        id = self.id

        kind = self.kind

        name = self.name

        requests = self.requests

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "bytes": bytes_,
                "deleted": deleted,
                "id": id,
                "kind": kind,
                "name": name,
                "requests": requests,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        bytes_ = d.pop("bytes")

        deleted = d.pop("deleted")

        id = d.pop("id")

        kind = d.pop("kind")

        name = d.pop("name")

        requests = d.pop("requests")

        transfer_item = cls(
            bytes_=bytes_,
            deleted=deleted,
            id=id,
            kind=kind,
            name=name,
            requests=requests,
        )

        return transfer_item
