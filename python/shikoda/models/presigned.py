from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.presigned_headers import PresignedHeaders


T = TypeVar("T", bound="Presigned")


@_attrs_define
class Presigned:
    """
    Attributes:
        expires_at (datetime.datetime):
        headers (PresignedHeaders): Send these headers with the upload
        method (str):
        url (str):
    """

    expires_at: datetime.datetime
    headers: PresignedHeaders
    method: str
    url: str

    def to_dict(self) -> dict[str, Any]:
        expires_at = self.expires_at.isoformat()

        headers = self.headers.to_dict()

        method = self.method

        url = self.url

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "expires_at": expires_at,
                "headers": headers,
                "method": method,
                "url": url,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.presigned_headers import PresignedHeaders  # noqa: PLC0415

        d = dict(src_dict)
        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))

        headers = PresignedHeaders.from_dict(d.pop("headers"))

        method = d.pop("method")

        url = d.pop("url")

        presigned = cls(
            expires_at=expires_at,
            headers=headers,
            method=method,
            url=url,
        )

        return presigned
