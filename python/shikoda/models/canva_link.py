from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.canva_link_design_type import CanvaLinkDesignType
from ..models.canva_link_unavailable import CanvaLinkUnavailable
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.failure import Failure
    from ..models.user import User


T = TypeVar("T", bound="CanvaLink")


@_attrs_define
class CanvaLink:
    """
    Attributes:
        autoplay (bool):
        design_id (str):
        edit_url (str): The design in Canva
        page_ms (int):
        syncing (bool): An export was asked for and hasn't happened yet
        changed_at (datetime.datetime | Unset):
        checked_at (datetime.datetime | Unset): When Shikoda last asked Canva
        design_type (CanvaLinkDesignType | Unset): What Canva says it is (known once it's been read)
        error (str | Unset): What Canva said when it refused (its code and message)
        failure (Failure | Unset):
        linked_by (User | Unset):
        live_url (str | Unset): Its public view link: players with a web view play it live in deployments that follow
            the latest version
        page (int | Unset): An image: the page it shows
        page_count (int | Unset):
        preview_only (bool | Unset):
        unavailable (CanvaLinkUnavailable | Unset): deleted: the design is gone; no_access: the account that linked it
            can't open it; unlinked: that account isn't linked; export_failed: Canva refused to export it (see error)
        unavailable_since (datetime.datetime | Unset):
    """

    autoplay: bool
    design_id: str
    edit_url: str
    page_ms: int
    syncing: bool
    changed_at: datetime.datetime | Unset = UNSET
    checked_at: datetime.datetime | Unset = UNSET
    design_type: CanvaLinkDesignType | Unset = UNSET
    error: str | Unset = UNSET
    failure: Failure | Unset = UNSET
    linked_by: User | Unset = UNSET
    live_url: str | Unset = UNSET
    page: int | Unset = UNSET
    page_count: int | Unset = UNSET
    preview_only: bool | Unset = UNSET
    unavailable: CanvaLinkUnavailable | Unset = UNSET
    unavailable_since: datetime.datetime | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        autoplay = self.autoplay

        design_id = self.design_id

        edit_url = self.edit_url

        page_ms = self.page_ms

        syncing = self.syncing

        changed_at: str | Unset = UNSET
        if not isinstance(self.changed_at, Unset):
            changed_at = self.changed_at.isoformat()

        checked_at: str | Unset = UNSET
        if not isinstance(self.checked_at, Unset):
            checked_at = self.checked_at.isoformat()

        design_type: str | Unset = UNSET
        if not isinstance(self.design_type, Unset):
            design_type = self.design_type.value

        error = self.error

        failure: dict[str, Any] | Unset = UNSET
        if not isinstance(self.failure, Unset):
            failure = self.failure.to_dict()

        linked_by: dict[str, Any] | Unset = UNSET
        if not isinstance(self.linked_by, Unset):
            linked_by = self.linked_by.to_dict()

        live_url = self.live_url

        page = self.page

        page_count = self.page_count

        preview_only = self.preview_only

        unavailable: str | Unset = UNSET
        if not isinstance(self.unavailable, Unset):
            unavailable = self.unavailable.value

        unavailable_since: str | Unset = UNSET
        if not isinstance(self.unavailable_since, Unset):
            unavailable_since = self.unavailable_since.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "autoplay": autoplay,
                "design_id": design_id,
                "edit_url": edit_url,
                "page_ms": page_ms,
                "syncing": syncing,
            }
        )
        if changed_at is not UNSET:
            field_dict["changed_at"] = changed_at
        if checked_at is not UNSET:
            field_dict["checked_at"] = checked_at
        if design_type is not UNSET:
            field_dict["design_type"] = design_type
        if error is not UNSET:
            field_dict["error"] = error
        if failure is not UNSET:
            field_dict["failure"] = failure
        if linked_by is not UNSET:
            field_dict["linked_by"] = linked_by
        if live_url is not UNSET:
            field_dict["live_url"] = live_url
        if page is not UNSET:
            field_dict["page"] = page
        if page_count is not UNSET:
            field_dict["page_count"] = page_count
        if preview_only is not UNSET:
            field_dict["preview_only"] = preview_only
        if unavailable is not UNSET:
            field_dict["unavailable"] = unavailable
        if unavailable_since is not UNSET:
            field_dict["unavailable_since"] = unavailable_since

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.failure import Failure  # noqa: PLC0415
        from ..models.user import User  # noqa: PLC0415

        d = dict(src_dict)
        autoplay = d.pop("autoplay")

        design_id = d.pop("design_id")

        edit_url = d.pop("edit_url")

        page_ms = d.pop("page_ms")

        syncing = d.pop("syncing")

        _changed_at = d.pop("changed_at", UNSET)
        changed_at: datetime.datetime | Unset
        if isinstance(_changed_at, Unset):
            changed_at = UNSET
        else:
            changed_at = datetime.datetime.fromisoformat(_changed_at)

        _checked_at = d.pop("checked_at", UNSET)
        checked_at: datetime.datetime | Unset
        if isinstance(_checked_at, Unset):
            checked_at = UNSET
        else:
            checked_at = datetime.datetime.fromisoformat(_checked_at)

        _design_type = d.pop("design_type", UNSET)
        design_type: CanvaLinkDesignType | Unset
        if isinstance(_design_type, Unset):
            design_type = UNSET
        else:
            design_type = CanvaLinkDesignType(_design_type)

        error = d.pop("error", UNSET)

        _failure = d.pop("failure", UNSET)
        failure: Failure | Unset
        if isinstance(_failure, Unset):
            failure = UNSET
        else:
            failure = Failure.from_dict(_failure)

        _linked_by = d.pop("linked_by", UNSET)
        linked_by: User | Unset
        if isinstance(_linked_by, Unset):
            linked_by = UNSET
        else:
            linked_by = User.from_dict(_linked_by)

        live_url = d.pop("live_url", UNSET)

        page = d.pop("page", UNSET)

        page_count = d.pop("page_count", UNSET)

        preview_only = d.pop("preview_only", UNSET)

        _unavailable = d.pop("unavailable", UNSET)
        unavailable: CanvaLinkUnavailable | Unset
        if isinstance(_unavailable, Unset):
            unavailable = UNSET
        else:
            unavailable = CanvaLinkUnavailable(_unavailable)

        _unavailable_since = d.pop("unavailable_since", UNSET)
        unavailable_since: datetime.datetime | Unset
        if isinstance(_unavailable_since, Unset):
            unavailable_since = UNSET
        else:
            unavailable_since = datetime.datetime.fromisoformat(_unavailable_since)

        canva_link = cls(
            autoplay=autoplay,
            design_id=design_id,
            edit_url=edit_url,
            page_ms=page_ms,
            syncing=syncing,
            changed_at=changed_at,
            checked_at=checked_at,
            design_type=design_type,
            error=error,
            failure=failure,
            linked_by=linked_by,
            live_url=live_url,
            page=page,
            page_count=page_count,
            preview_only=preview_only,
            unavailable=unavailable,
            unavailable_since=unavailable_since,
        )

        return canva_link
