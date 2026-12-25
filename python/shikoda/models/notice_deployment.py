from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.notice_deployment_state import NoticeDeploymentState
from ..types import UNSET, Unset

T = TypeVar("T", bound="NoticeDeployment")


@_attrs_define
class NoticeDeployment:
    """
    Attributes:
        id (UUID):
        name (str):
        state (NoticeDeploymentState):
        note (str | Unset): The approver's note
    """

    id: UUID
    name: str
    state: NoticeDeploymentState
    note: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        name = self.name

        state = self.state.value

        note = self.note

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "name": name,
                "state": state,
            }
        )
        if note is not UNSET:
            field_dict["note"] = note

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        name = d.pop("name")

        state = NoticeDeploymentState(d.pop("state"))

        note = d.pop("note", UNSET)

        notice_deployment = cls(
            id=id,
            name=name,
            state=state,
            note=note,
        )

        return notice_deployment
