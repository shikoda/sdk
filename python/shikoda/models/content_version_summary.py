from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.content_version_summary_reason import ContentVersionSummaryReason
from ..models.content_version_summary_status import ContentVersionSummaryStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.author_ref import AuthorRef


T = TypeVar("T", bound="ContentVersionSummary")


@_attrs_define
class ContentVersionSummary:
    """
    Attributes:
        latest (bool):
        name (str):
        number (int):
        reason (ContentVersionSummaryReason): Why it was written; existing: it was there when versions began
        saved_at (datetime.datetime):
        status (ContentVersionSummaryStatus):
        duration_ms (int | Unset):
        height (int | Unset):
        saved_by (AuthorRef | Unset):
        thumbnail_url (str | Unset):
        width (int | Unset):
    """

    latest: bool
    name: str
    number: int
    reason: ContentVersionSummaryReason
    saved_at: datetime.datetime
    status: ContentVersionSummaryStatus
    duration_ms: int | Unset = UNSET
    height: int | Unset = UNSET
    saved_by: AuthorRef | Unset = UNSET
    thumbnail_url: str | Unset = UNSET
    width: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        latest = self.latest

        name = self.name

        number = self.number

        reason = self.reason.value

        saved_at = self.saved_at.isoformat()

        status = self.status.value

        duration_ms = self.duration_ms

        height = self.height

        saved_by: dict[str, Any] | Unset = UNSET
        if not isinstance(self.saved_by, Unset):
            saved_by = self.saved_by.to_dict()

        thumbnail_url = self.thumbnail_url

        width = self.width

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "latest": latest,
                "name": name,
                "number": number,
                "reason": reason,
                "saved_at": saved_at,
                "status": status,
            }
        )
        if duration_ms is not UNSET:
            field_dict["duration_ms"] = duration_ms
        if height is not UNSET:
            field_dict["height"] = height
        if saved_by is not UNSET:
            field_dict["saved_by"] = saved_by
        if thumbnail_url is not UNSET:
            field_dict["thumbnail_url"] = thumbnail_url
        if width is not UNSET:
            field_dict["width"] = width

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.author_ref import AuthorRef  # noqa: PLC0415

        d = dict(src_dict)
        latest = d.pop("latest")

        name = d.pop("name")

        number = d.pop("number")

        reason = ContentVersionSummaryReason(d.pop("reason"))

        saved_at = datetime.datetime.fromisoformat(d.pop("saved_at"))

        status = ContentVersionSummaryStatus(d.pop("status"))

        duration_ms = d.pop("duration_ms", UNSET)

        height = d.pop("height", UNSET)

        _saved_by = d.pop("saved_by", UNSET)
        saved_by: AuthorRef | Unset
        if isinstance(_saved_by, Unset):
            saved_by = UNSET
        else:
            saved_by = AuthorRef.from_dict(_saved_by)

        thumbnail_url = d.pop("thumbnail_url", UNSET)

        width = d.pop("width", UNSET)

        content_version_summary = cls(
            latest=latest,
            name=name,
            number=number,
            reason=reason,
            saved_at=saved_at,
            status=status,
            duration_ms=duration_ms,
            height=height,
            saved_by=saved_by,
            thumbnail_url=thumbnail_url,
            width=width,
        )

        return content_version_summary
