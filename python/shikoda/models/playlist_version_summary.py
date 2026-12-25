from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.author_ref import AuthorRef


T = TypeVar("T", bound="PlaylistVersionSummary")


@_attrs_define
class PlaylistVersionSummary:
    """
    Attributes:
        changed (list[str] | None): What changed from the version before: name, description, loop, transition, items,
            graph; empty for the first
        item_count (int): Items, or a graph's nodes
        latest (bool): It's the playlist as it is now
        name (str):
        number (int):
        saved_at (datetime.datetime):
        restored_from (int | Unset): The version it brought back
        saved_by (AuthorRef | Unset):
    """

    changed: list[str] | None
    item_count: int
    latest: bool
    name: str
    number: int
    saved_at: datetime.datetime
    restored_from: int | Unset = UNSET
    saved_by: AuthorRef | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        changed: list[str] | None
        if isinstance(self.changed, list):
            changed = self.changed

        else:
            changed = self.changed

        item_count = self.item_count

        latest = self.latest

        name = self.name

        number = self.number

        saved_at = self.saved_at.isoformat()

        restored_from = self.restored_from

        saved_by: dict[str, Any] | Unset = UNSET
        if not isinstance(self.saved_by, Unset):
            saved_by = self.saved_by.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "changed": changed,
                "item_count": item_count,
                "latest": latest,
                "name": name,
                "number": number,
                "saved_at": saved_at,
            }
        )
        if restored_from is not UNSET:
            field_dict["restored_from"] = restored_from
        if saved_by is not UNSET:
            field_dict["saved_by"] = saved_by

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.author_ref import AuthorRef  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_changed(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                changed_type_0 = cast(list[str], data)

                return changed_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        changed = _parse_changed(d.pop("changed"))

        item_count = d.pop("item_count")

        latest = d.pop("latest")

        name = d.pop("name")

        number = d.pop("number")

        saved_at = datetime.datetime.fromisoformat(d.pop("saved_at"))

        restored_from = d.pop("restored_from", UNSET)

        _saved_by = d.pop("saved_by", UNSET)
        saved_by: AuthorRef | Unset
        if isinstance(_saved_by, Unset):
            saved_by = UNSET
        else:
            saved_by = AuthorRef.from_dict(_saved_by)

        playlist_version_summary = cls(
            changed=changed,
            item_count=item_count,
            latest=latest,
            name=name,
            number=number,
            saved_at=saved_at,
            restored_from=restored_from,
            saved_by=saved_by,
        )

        return playlist_version_summary
