from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.deployment_ref_kind import DeploymentRefKind
from ..types import UNSET, Unset

T = TypeVar("T", bound="DeploymentRef")


@_attrs_define
class DeploymentRef:
    """
    Attributes:
        id (UUID):
        kind (DeploymentRefKind):
        name (str):
        content_id (UUID | Unset):
        content_version (int | Unset):
        ends_at (datetime.datetime | Unset):
        follows_latest (bool | Unset): It takes each new version as it's saved
        playlist_id (UUID | Unset):
        playlist_version (int | Unset):
        schedule_id (UUID | Unset):
        schedule_version (int | Unset):
    """

    id: UUID
    kind: DeploymentRefKind
    name: str
    content_id: UUID | Unset = UNSET
    content_version: int | Unset = UNSET
    ends_at: datetime.datetime | Unset = UNSET
    follows_latest: bool | Unset = UNSET
    playlist_id: UUID | Unset = UNSET
    playlist_version: int | Unset = UNSET
    schedule_id: UUID | Unset = UNSET
    schedule_version: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        kind = self.kind.value

        name = self.name

        content_id: str | Unset = UNSET
        if not isinstance(self.content_id, Unset):
            content_id = str(self.content_id)

        content_version = self.content_version

        ends_at: str | Unset = UNSET
        if not isinstance(self.ends_at, Unset):
            ends_at = self.ends_at.isoformat()

        follows_latest = self.follows_latest

        playlist_id: str | Unset = UNSET
        if not isinstance(self.playlist_id, Unset):
            playlist_id = str(self.playlist_id)

        playlist_version = self.playlist_version

        schedule_id: str | Unset = UNSET
        if not isinstance(self.schedule_id, Unset):
            schedule_id = str(self.schedule_id)

        schedule_version = self.schedule_version

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "kind": kind,
                "name": name,
            }
        )
        if content_id is not UNSET:
            field_dict["content_id"] = content_id
        if content_version is not UNSET:
            field_dict["content_version"] = content_version
        if ends_at is not UNSET:
            field_dict["ends_at"] = ends_at
        if follows_latest is not UNSET:
            field_dict["follows_latest"] = follows_latest
        if playlist_id is not UNSET:
            field_dict["playlist_id"] = playlist_id
        if playlist_version is not UNSET:
            field_dict["playlist_version"] = playlist_version
        if schedule_id is not UNSET:
            field_dict["schedule_id"] = schedule_id
        if schedule_version is not UNSET:
            field_dict["schedule_version"] = schedule_version

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        kind = DeploymentRefKind(d.pop("kind"))

        name = d.pop("name")

        _content_id = d.pop("content_id", UNSET)
        content_id: UUID | Unset
        if isinstance(_content_id, Unset):
            content_id = UNSET
        else:
            content_id = UUID(_content_id)

        content_version = d.pop("content_version", UNSET)

        _ends_at = d.pop("ends_at", UNSET)
        ends_at: datetime.datetime | Unset
        if isinstance(_ends_at, Unset):
            ends_at = UNSET
        else:
            ends_at = datetime.datetime.fromisoformat(_ends_at)

        follows_latest = d.pop("follows_latest", UNSET)

        _playlist_id = d.pop("playlist_id", UNSET)
        playlist_id: UUID | Unset
        if isinstance(_playlist_id, Unset):
            playlist_id = UNSET
        else:
            playlist_id = UUID(_playlist_id)

        playlist_version = d.pop("playlist_version", UNSET)

        _schedule_id = d.pop("schedule_id", UNSET)
        schedule_id: UUID | Unset
        if isinstance(_schedule_id, Unset):
            schedule_id = UNSET
        else:
            schedule_id = UUID(_schedule_id)

        schedule_version = d.pop("schedule_version", UNSET)

        deployment_ref = cls(
            id=id,
            kind=kind,
            name=name,
            content_id=content_id,
            content_version=content_version,
            ends_at=ends_at,
            follows_latest=follows_latest,
            playlist_id=playlist_id,
            playlist_version=playlist_version,
            schedule_id=schedule_id,
            schedule_version=schedule_version,
        )

        return deployment_ref
