from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.plan_segment_kind import PlanSegmentKind
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.deployment_ref import DeploymentRef


T = TypeVar("T", bound="PlanSegment")


@_attrs_define
class PlanSegment:
    """
    Attributes:
        from_ (datetime.datetime):
        kind (PlanSegmentKind): What plays
        until (datetime.datetime):
        color (str | Unset): The schedule slot's colour
        content_id (UUID | Unset):
        deployment (DeploymentRef | Unset):
        name (str | Unset): The playlist's, design's or content's name
        playlist_id (UUID | Unset):
        schedule_id (UUID | Unset): From a schedule's slot
    """

    from_: datetime.datetime
    kind: PlanSegmentKind
    until: datetime.datetime
    color: str | Unset = UNSET
    content_id: UUID | Unset = UNSET
    deployment: DeploymentRef | Unset = UNSET
    name: str | Unset = UNSET
    playlist_id: UUID | Unset = UNSET
    schedule_id: UUID | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from_ = self.from_.isoformat()

        kind = self.kind.value

        until = self.until.isoformat()

        color = self.color

        content_id: str | Unset = UNSET
        if not isinstance(self.content_id, Unset):
            content_id = str(self.content_id)

        deployment: dict[str, Any] | Unset = UNSET
        if not isinstance(self.deployment, Unset):
            deployment = self.deployment.to_dict()

        name = self.name

        playlist_id: str | Unset = UNSET
        if not isinstance(self.playlist_id, Unset):
            playlist_id = str(self.playlist_id)

        schedule_id: str | Unset = UNSET
        if not isinstance(self.schedule_id, Unset):
            schedule_id = str(self.schedule_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "from": from_,
                "kind": kind,
                "until": until,
            }
        )
        if color is not UNSET:
            field_dict["color"] = color
        if content_id is not UNSET:
            field_dict["content_id"] = content_id
        if deployment is not UNSET:
            field_dict["deployment"] = deployment
        if name is not UNSET:
            field_dict["name"] = name
        if playlist_id is not UNSET:
            field_dict["playlist_id"] = playlist_id
        if schedule_id is not UNSET:
            field_dict["schedule_id"] = schedule_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.deployment_ref import DeploymentRef  # noqa: PLC0415

        d = dict(src_dict)
        from_ = datetime.datetime.fromisoformat(d.pop("from"))

        kind = PlanSegmentKind(d.pop("kind"))

        until = datetime.datetime.fromisoformat(d.pop("until"))

        color = d.pop("color", UNSET)

        _content_id = d.pop("content_id", UNSET)
        content_id: UUID | Unset
        if isinstance(_content_id, Unset):
            content_id = UNSET
        else:
            content_id = UUID(_content_id)

        _deployment = d.pop("deployment", UNSET)
        deployment: DeploymentRef | Unset
        if isinstance(_deployment, Unset):
            deployment = UNSET
        else:
            deployment = DeploymentRef.from_dict(_deployment)

        name = d.pop("name", UNSET)

        _playlist_id = d.pop("playlist_id", UNSET)
        playlist_id: UUID | Unset
        if isinstance(_playlist_id, Unset):
            playlist_id = UNSET
        else:
            playlist_id = UUID(_playlist_id)

        _schedule_id = d.pop("schedule_id", UNSET)
        schedule_id: UUID | Unset
        if isinstance(_schedule_id, Unset):
            schedule_id = UNSET
        else:
            schedule_id = UUID(_schedule_id)

        plan_segment = cls(
            from_=from_,
            kind=kind,
            until=until,
            color=color,
            content_id=content_id,
            deployment=deployment,
            name=name,
            playlist_id=playlist_id,
            schedule_id=schedule_id,
        )

        return plan_segment
