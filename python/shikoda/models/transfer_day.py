from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="TransferDay")


@_attrs_define
class TransferDay:
    """
    Attributes:
        day (str):
        downloaded_bytes (int):
        requests (int): Requests the media CDN answered for the library's files
        uploaded_bytes (int):
        uploads (int): Files added to the library
    """

    day: str
    downloaded_bytes: int
    requests: int
    uploaded_bytes: int
    uploads: int

    def to_dict(self) -> dict[str, Any]:
        day = self.day

        downloaded_bytes = self.downloaded_bytes

        requests = self.requests

        uploaded_bytes = self.uploaded_bytes

        uploads = self.uploads

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "day": day,
                "downloaded_bytes": downloaded_bytes,
                "requests": requests,
                "uploaded_bytes": uploaded_bytes,
                "uploads": uploads,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        day = d.pop("day")

        downloaded_bytes = d.pop("downloaded_bytes")

        requests = d.pop("requests")

        uploaded_bytes = d.pop("uploaded_bytes")

        uploads = d.pop("uploads")

        transfer_day = cls(
            day=day,
            downloaded_bytes=downloaded_bytes,
            requests=requests,
            uploaded_bytes=uploaded_bytes,
            uploads=uploads,
        )

        return transfer_day
