from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="QRCodeInfo")


@_attrs_define
class QRCodeInfo:
    """
    Attributes:
        code (str):
        content_id (str): The design or component the code's layer is in
        created_at (datetime.datetime):
        design (str): Its name
        kind (str): design or component
        layer_id (str):
        layer_name (str):
        link (str): Where scans go
        scan_link (str): The short link the QR code shows
        deleted (bool | Unset): The design was deleted
    """

    code: str
    content_id: str
    created_at: datetime.datetime
    design: str
    kind: str
    layer_id: str
    layer_name: str
    link: str
    scan_link: str
    deleted: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        code = self.code

        content_id = self.content_id

        created_at = self.created_at.isoformat()

        design = self.design

        kind = self.kind

        layer_id = self.layer_id

        layer_name = self.layer_name

        link = self.link

        scan_link = self.scan_link

        deleted = self.deleted

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "code": code,
                "content_id": content_id,
                "created_at": created_at,
                "design": design,
                "kind": kind,
                "layer_id": layer_id,
                "layer_name": layer_name,
                "link": link,
                "scan_link": scan_link,
            }
        )
        if deleted is not UNSET:
            field_dict["deleted"] = deleted

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        code = d.pop("code")

        content_id = d.pop("content_id")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        design = d.pop("design")

        kind = d.pop("kind")

        layer_id = d.pop("layer_id")

        layer_name = d.pop("layer_name")

        link = d.pop("link")

        scan_link = d.pop("scan_link")

        deleted = d.pop("deleted", UNSET)

        qr_code_info = cls(
            code=code,
            content_id=content_id,
            created_at=created_at,
            design=design,
            kind=kind,
            layer_id=layer_id,
            layer_name=layer_name,
            link=link,
            scan_link=scan_link,
            deleted=deleted,
        )

        return qr_code_info
