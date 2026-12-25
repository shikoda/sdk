from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..models.create_deployment_input_body_kind import CreateDeploymentInputBodyKind
from ..models.create_deployment_input_body_priority import CreateDeploymentInputBodyPriority
from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateDeploymentInputBody")


@_attrs_define
class CreateDeploymentInputBody:
    """
    Attributes:
        schema (str | Unset): A URL to the JSON Schema for this object.
        content_id (UUID | Unset): Content deployments: a ready content item
        content_version (int | Unset): Content deployments: shows just this version (the current one). Default: the
            latest, and each new version once it's ready
        download_now (bool | Unset): Its screens download its files at once, outside the organization's download hours
        duration_minutes (int | Unset): Instead of ends_at: this long after it starts
        ends_at (datetime.datetime | Unset): Default: until it's stopped
        everywhere (bool | Unset): Every screen of the organization's, now and later
        kind (CreateDeploymentInputBodyKind | Unset): Default playlist. Content shows one content item (content_id): an
            image stays on, a video loops. Schedule (schedule_id) shows its slots' playlists at their times, in each
            screen's local time, and what's deployed beneath it outside them. Maintenance shows a standard message on its
            screens and wins over every other deployment there
        location_ids (list[str] | None | Unset): Every screen at these locations, now and later
        name (str | Unset): Default: the playlist's name and version, or Maintenance
        playlist_id (UUID | Unset): Playlist deployments
        playlist_version (int | Unset): Shows just this version. Default: the latest, and each new version as it's saved
        priority (CreateDeploymentInputBodyPriority | Unset): Default normal. On a screen the highest priority in effect
            wins, whatever started later; among equals the one that started last. With an end, an override hands screens
            back to what's beneath by itself. Not for maintenance, which wins over all three
        schedule_id (UUID | Unset): Schedule deployments
        schedule_version (int | Unset): Schedule deployments: shows just this version. Default: the latest, and each new
            version as it's saved
        screen_ids (list[str] | None | Unset): Not screens on a video wall: deploy to the wall
        starts_at (datetime.datetime | Unset): Default: now
        wall_ids (list[str] | None | Unset): Video walls: all their screens, together
    """

    schema: str | Unset = UNSET
    content_id: UUID | Unset = UNSET
    content_version: int | Unset = UNSET
    download_now: bool | Unset = UNSET
    duration_minutes: int | Unset = UNSET
    ends_at: datetime.datetime | Unset = UNSET
    everywhere: bool | Unset = UNSET
    kind: CreateDeploymentInputBodyKind | Unset = UNSET
    location_ids: list[str] | None | Unset = UNSET
    name: str | Unset = UNSET
    playlist_id: UUID | Unset = UNSET
    playlist_version: int | Unset = UNSET
    priority: CreateDeploymentInputBodyPriority | Unset = UNSET
    schedule_id: UUID | Unset = UNSET
    schedule_version: int | Unset = UNSET
    screen_ids: list[str] | None | Unset = UNSET
    starts_at: datetime.datetime | Unset = UNSET
    wall_ids: list[str] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        schema = self.schema

        content_id: str | Unset = UNSET
        if not isinstance(self.content_id, Unset):
            content_id = str(self.content_id)

        content_version = self.content_version

        download_now = self.download_now

        duration_minutes = self.duration_minutes

        ends_at: str | Unset = UNSET
        if not isinstance(self.ends_at, Unset):
            ends_at = self.ends_at.isoformat()

        everywhere = self.everywhere

        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind.value

        location_ids: list[str] | None | Unset
        if isinstance(self.location_ids, Unset):
            location_ids = UNSET
        elif isinstance(self.location_ids, list):
            location_ids = self.location_ids

        else:
            location_ids = self.location_ids

        name = self.name

        playlist_id: str | Unset = UNSET
        if not isinstance(self.playlist_id, Unset):
            playlist_id = str(self.playlist_id)

        playlist_version = self.playlist_version

        priority: str | Unset = UNSET
        if not isinstance(self.priority, Unset):
            priority = self.priority.value

        schedule_id: str | Unset = UNSET
        if not isinstance(self.schedule_id, Unset):
            schedule_id = str(self.schedule_id)

        schedule_version = self.schedule_version

        screen_ids: list[str] | None | Unset
        if isinstance(self.screen_ids, Unset):
            screen_ids = UNSET
        elif isinstance(self.screen_ids, list):
            screen_ids = self.screen_ids

        else:
            screen_ids = self.screen_ids

        starts_at: str | Unset = UNSET
        if not isinstance(self.starts_at, Unset):
            starts_at = self.starts_at.isoformat()

        wall_ids: list[str] | None | Unset
        if isinstance(self.wall_ids, Unset):
            wall_ids = UNSET
        elif isinstance(self.wall_ids, list):
            wall_ids = self.wall_ids

        else:
            wall_ids = self.wall_ids

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if content_id is not UNSET:
            field_dict["content_id"] = content_id
        if content_version is not UNSET:
            field_dict["content_version"] = content_version
        if download_now is not UNSET:
            field_dict["download_now"] = download_now
        if duration_minutes is not UNSET:
            field_dict["duration_minutes"] = duration_minutes
        if ends_at is not UNSET:
            field_dict["ends_at"] = ends_at
        if everywhere is not UNSET:
            field_dict["everywhere"] = everywhere
        if kind is not UNSET:
            field_dict["kind"] = kind
        if location_ids is not UNSET:
            field_dict["location_ids"] = location_ids
        if name is not UNSET:
            field_dict["name"] = name
        if playlist_id is not UNSET:
            field_dict["playlist_id"] = playlist_id
        if playlist_version is not UNSET:
            field_dict["playlist_version"] = playlist_version
        if priority is not UNSET:
            field_dict["priority"] = priority
        if schedule_id is not UNSET:
            field_dict["schedule_id"] = schedule_id
        if schedule_version is not UNSET:
            field_dict["schedule_version"] = schedule_version
        if screen_ids is not UNSET:
            field_dict["screen_ids"] = screen_ids
        if starts_at is not UNSET:
            field_dict["starts_at"] = starts_at
        if wall_ids is not UNSET:
            field_dict["wall_ids"] = wall_ids

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        schema = d.pop("$schema", UNSET)

        _content_id = d.pop("content_id", UNSET)
        content_id: UUID | Unset
        if isinstance(_content_id, Unset):
            content_id = UNSET
        else:
            content_id = UUID(_content_id)

        content_version = d.pop("content_version", UNSET)

        download_now = d.pop("download_now", UNSET)

        duration_minutes = d.pop("duration_minutes", UNSET)

        _ends_at = d.pop("ends_at", UNSET)
        ends_at: datetime.datetime | Unset
        if isinstance(_ends_at, Unset):
            ends_at = UNSET
        else:
            ends_at = datetime.datetime.fromisoformat(_ends_at)

        everywhere = d.pop("everywhere", UNSET)

        _kind = d.pop("kind", UNSET)
        kind: CreateDeploymentInputBodyKind | Unset
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = CreateDeploymentInputBodyKind(_kind)

        def _parse_location_ids(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                location_ids_type_0 = cast(list[str], data)

                return location_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        location_ids = _parse_location_ids(d.pop("location_ids", UNSET))

        name = d.pop("name", UNSET)

        _playlist_id = d.pop("playlist_id", UNSET)
        playlist_id: UUID | Unset
        if isinstance(_playlist_id, Unset):
            playlist_id = UNSET
        else:
            playlist_id = UUID(_playlist_id)

        playlist_version = d.pop("playlist_version", UNSET)

        _priority = d.pop("priority", UNSET)
        priority: CreateDeploymentInputBodyPriority | Unset
        if isinstance(_priority, Unset):
            priority = UNSET
        else:
            priority = CreateDeploymentInputBodyPriority(_priority)

        _schedule_id = d.pop("schedule_id", UNSET)
        schedule_id: UUID | Unset
        if isinstance(_schedule_id, Unset):
            schedule_id = UNSET
        else:
            schedule_id = UUID(_schedule_id)

        schedule_version = d.pop("schedule_version", UNSET)

        def _parse_screen_ids(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                screen_ids_type_0 = cast(list[str], data)

                return screen_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        screen_ids = _parse_screen_ids(d.pop("screen_ids", UNSET))

        _starts_at = d.pop("starts_at", UNSET)
        starts_at: datetime.datetime | Unset
        if isinstance(_starts_at, Unset):
            starts_at = UNSET
        else:
            starts_at = datetime.datetime.fromisoformat(_starts_at)

        def _parse_wall_ids(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                wall_ids_type_0 = cast(list[str], data)

                return wall_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        wall_ids = _parse_wall_ids(d.pop("wall_ids", UNSET))

        create_deployment_input_body = cls(
            schema=schema,
            content_id=content_id,
            content_version=content_version,
            download_now=download_now,
            duration_minutes=duration_minutes,
            ends_at=ends_at,
            everywhere=everywhere,
            kind=kind,
            location_ids=location_ids,
            name=name,
            playlist_id=playlist_id,
            playlist_version=playlist_version,
            priority=priority,
            schedule_id=schedule_id,
            schedule_version=schedule_version,
            screen_ids=screen_ids,
            starts_at=starts_at,
            wall_ids=wall_ids,
        )

        return create_deployment_input_body
