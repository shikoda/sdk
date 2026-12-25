from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.review_state import ReviewState
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.author_ref import AuthorRef


T = TypeVar("T", bound="Review")


@_attrs_define
class Review:
    """
    Attributes:
        state (ReviewState):
        at (datetime.datetime | Unset):
        by (AuthorRef | Unset):
        note (str | Unset): Why, in the approver's words
    """

    state: ReviewState
    at: datetime.datetime | Unset = UNSET
    by: AuthorRef | Unset = UNSET
    note: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        state = self.state.value

        at: str | Unset = UNSET
        if not isinstance(self.at, Unset):
            at = self.at.isoformat()

        by: dict[str, Any] | Unset = UNSET
        if not isinstance(self.by, Unset):
            by = self.by.to_dict()

        note = self.note

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "state": state,
            }
        )
        if at is not UNSET:
            field_dict["at"] = at
        if by is not UNSET:
            field_dict["by"] = by
        if note is not UNSET:
            field_dict["note"] = note

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.author_ref import AuthorRef  # noqa: PLC0415

        d = dict(src_dict)
        state = ReviewState(d.pop("state"))

        _at = d.pop("at", UNSET)
        at: datetime.datetime | Unset
        if isinstance(_at, Unset):
            at = UNSET
        else:
            at = datetime.datetime.fromisoformat(_at)

        _by = d.pop("by", UNSET)
        by: AuthorRef | Unset
        if isinstance(_by, Unset):
            by = UNSET
        else:
            by = AuthorRef.from_dict(_by)

        note = d.pop("note", UNSET)

        review = cls(
            state=state,
            at=at,
            by=by,
            note=note,
        )

        return review
