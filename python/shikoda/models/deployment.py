from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..models.deployment_kind import DeploymentKind
from ..models.deployment_priority import DeploymentPriority
from ..models.deployment_state import DeploymentState
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.author_ref import AuthorRef
    from ..models.deployment_content import DeploymentContent
    from ..models.deployment_playlist import DeploymentPlaylist
    from ..models.deployment_schedule import DeploymentSchedule
    from ..models.deployment_screen import DeploymentScreen
    from ..models.review import Review


T = TypeVar("T", bound="Deployment")


@_attrs_define
class Deployment:
    """
    Attributes:
        created_at (datetime.datetime):
        download_now (bool): Its screens download its files at once, outside the organization's download hours
        everywhere (bool):
        follows_latest (bool): It takes each new version of its playlist, schedule or content item as it's saved
            (content once it's ready); else it stays on the version it shows
        id (UUID):
        item_count (int): Items screens play
        kind (DeploymentKind):
        location_ids (list[str] | None):
        name (str):
        priority (DeploymentPriority): Higher wins on a screen whatever started later; alerts and maintenance win over
            all three
        screen_ids (list[str] | None):
        showing_on (int): Screens showing it now
        starts_at (datetime.datetime):
        state (DeploymentState): waiting: for approval, and on no screen until it's approved; rejected: it never will be
        wall_ids (list[str] | None): Video walls it goes to
        schema (str | Unset): A URL to the JSON Schema for this object.
        content (DeploymentContent | Unset):
        created_by (AuthorRef | Unset):
        ends_at (datetime.datetime | Unset):
        playlist (DeploymentPlaylist | Unset):
        ready_on (int | Unset): get-deployment: screens whose player has all its files
        review (Review | Unset):
        schedule (DeploymentSchedule | Unset):
        screens (list[DeploymentScreen] | None | Unset):
        stopped_at (datetime.datetime | Unset):
        stopped_by (AuthorRef | Unset):
    """

    created_at: datetime.datetime
    download_now: bool
    everywhere: bool
    follows_latest: bool
    id: UUID
    item_count: int
    kind: DeploymentKind
    location_ids: list[str] | None
    name: str
    priority: DeploymentPriority
    screen_ids: list[str] | None
    showing_on: int
    starts_at: datetime.datetime
    state: DeploymentState
    wall_ids: list[str] | None
    schema: str | Unset = UNSET
    content: DeploymentContent | Unset = UNSET
    created_by: AuthorRef | Unset = UNSET
    ends_at: datetime.datetime | Unset = UNSET
    playlist: DeploymentPlaylist | Unset = UNSET
    ready_on: int | Unset = UNSET
    review: Review | Unset = UNSET
    schedule: DeploymentSchedule | Unset = UNSET
    screens: list[DeploymentScreen] | None | Unset = UNSET
    stopped_at: datetime.datetime | Unset = UNSET
    stopped_by: AuthorRef | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        created_at = self.created_at.isoformat()

        download_now = self.download_now

        everywhere = self.everywhere

        follows_latest = self.follows_latest

        id = str(self.id)

        item_count = self.item_count

        kind = self.kind.value

        location_ids: list[str] | None
        if isinstance(self.location_ids, list):
            location_ids = self.location_ids

        else:
            location_ids = self.location_ids

        name = self.name

        priority = self.priority.value

        screen_ids: list[str] | None
        if isinstance(self.screen_ids, list):
            screen_ids = self.screen_ids

        else:
            screen_ids = self.screen_ids

        showing_on = self.showing_on

        starts_at = self.starts_at.isoformat()

        state = self.state.value

        wall_ids: list[str] | None
        if isinstance(self.wall_ids, list):
            wall_ids = self.wall_ids

        else:
            wall_ids = self.wall_ids

        schema = self.schema

        content: dict[str, Any] | Unset = UNSET
        if not isinstance(self.content, Unset):
            content = self.content.to_dict()

        created_by: dict[str, Any] | Unset = UNSET
        if not isinstance(self.created_by, Unset):
            created_by = self.created_by.to_dict()

        ends_at: str | Unset = UNSET
        if not isinstance(self.ends_at, Unset):
            ends_at = self.ends_at.isoformat()

        playlist: dict[str, Any] | Unset = UNSET
        if not isinstance(self.playlist, Unset):
            playlist = self.playlist.to_dict()

        ready_on = self.ready_on

        review: dict[str, Any] | Unset = UNSET
        if not isinstance(self.review, Unset):
            review = self.review.to_dict()

        schedule: dict[str, Any] | Unset = UNSET
        if not isinstance(self.schedule, Unset):
            schedule = self.schedule.to_dict()

        screens: list[dict[str, Any]] | None | Unset
        if isinstance(self.screens, Unset):
            screens = UNSET
        elif isinstance(self.screens, list):
            screens = []
            for screens_type_0_item_data in self.screens:
                screens_type_0_item = screens_type_0_item_data.to_dict()
                screens.append(screens_type_0_item)

        else:
            screens = self.screens

        stopped_at: str | Unset = UNSET
        if not isinstance(self.stopped_at, Unset):
            stopped_at = self.stopped_at.isoformat()

        stopped_by: dict[str, Any] | Unset = UNSET
        if not isinstance(self.stopped_by, Unset):
            stopped_by = self.stopped_by.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "created_at": created_at,
                "download_now": download_now,
                "everywhere": everywhere,
                "follows_latest": follows_latest,
                "id": id,
                "item_count": item_count,
                "kind": kind,
                "location_ids": location_ids,
                "name": name,
                "priority": priority,
                "screen_ids": screen_ids,
                "showing_on": showing_on,
                "starts_at": starts_at,
                "state": state,
                "wall_ids": wall_ids,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if content is not UNSET:
            field_dict["content"] = content
        if created_by is not UNSET:
            field_dict["created_by"] = created_by
        if ends_at is not UNSET:
            field_dict["ends_at"] = ends_at
        if playlist is not UNSET:
            field_dict["playlist"] = playlist
        if ready_on is not UNSET:
            field_dict["ready_on"] = ready_on
        if review is not UNSET:
            field_dict["review"] = review
        if schedule is not UNSET:
            field_dict["schedule"] = schedule
        if screens is not UNSET:
            field_dict["screens"] = screens
        if stopped_at is not UNSET:
            field_dict["stopped_at"] = stopped_at
        if stopped_by is not UNSET:
            field_dict["stopped_by"] = stopped_by

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.author_ref import AuthorRef  # noqa: PLC0415
        from ..models.deployment_content import DeploymentContent  # noqa: PLC0415
        from ..models.deployment_playlist import DeploymentPlaylist  # noqa: PLC0415
        from ..models.deployment_schedule import DeploymentSchedule  # noqa: PLC0415
        from ..models.deployment_screen import DeploymentScreen  # noqa: PLC0415
        from ..models.review import Review  # noqa: PLC0415

        d = dict(src_dict)
        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        download_now = d.pop("download_now")

        everywhere = d.pop("everywhere")

        follows_latest = d.pop("follows_latest")

        id = UUID(d.pop("id"))

        item_count = d.pop("item_count")

        kind = DeploymentKind(d.pop("kind"))

        def _parse_location_ids(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                location_ids_type_0 = cast(list[str], data)

                return location_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        location_ids = _parse_location_ids(d.pop("location_ids"))

        name = d.pop("name")

        priority = DeploymentPriority(d.pop("priority"))

        def _parse_screen_ids(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                screen_ids_type_0 = cast(list[str], data)

                return screen_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        screen_ids = _parse_screen_ids(d.pop("screen_ids"))

        showing_on = d.pop("showing_on")

        starts_at = datetime.datetime.fromisoformat(d.pop("starts_at"))

        state = DeploymentState(d.pop("state"))

        def _parse_wall_ids(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                wall_ids_type_0 = cast(list[str], data)

                return wall_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        wall_ids = _parse_wall_ids(d.pop("wall_ids"))

        schema = d.pop("$schema", UNSET)

        _content = d.pop("content", UNSET)
        content: DeploymentContent | Unset
        if isinstance(_content, Unset):
            content = UNSET
        else:
            content = DeploymentContent.from_dict(_content)

        _created_by = d.pop("created_by", UNSET)
        created_by: AuthorRef | Unset
        if isinstance(_created_by, Unset):
            created_by = UNSET
        else:
            created_by = AuthorRef.from_dict(_created_by)

        _ends_at = d.pop("ends_at", UNSET)
        ends_at: datetime.datetime | Unset
        if isinstance(_ends_at, Unset):
            ends_at = UNSET
        else:
            ends_at = datetime.datetime.fromisoformat(_ends_at)

        _playlist = d.pop("playlist", UNSET)
        playlist: DeploymentPlaylist | Unset
        if isinstance(_playlist, Unset):
            playlist = UNSET
        else:
            playlist = DeploymentPlaylist.from_dict(_playlist)

        ready_on = d.pop("ready_on", UNSET)

        _review = d.pop("review", UNSET)
        review: Review | Unset
        if isinstance(_review, Unset):
            review = UNSET
        else:
            review = Review.from_dict(_review)

        _schedule = d.pop("schedule", UNSET)
        schedule: DeploymentSchedule | Unset
        if isinstance(_schedule, Unset):
            schedule = UNSET
        else:
            schedule = DeploymentSchedule.from_dict(_schedule)

        def _parse_screens(data: object) -> list[DeploymentScreen] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                screens_type_0 = []
                _screens_type_0 = data
                for screens_type_0_item_data in _screens_type_0:
                    screens_type_0_item = DeploymentScreen.from_dict(screens_type_0_item_data)

                    screens_type_0.append(screens_type_0_item)

                return screens_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[DeploymentScreen] | None | Unset, data)

        screens = _parse_screens(d.pop("screens", UNSET))

        _stopped_at = d.pop("stopped_at", UNSET)
        stopped_at: datetime.datetime | Unset
        if isinstance(_stopped_at, Unset):
            stopped_at = UNSET
        else:
            stopped_at = datetime.datetime.fromisoformat(_stopped_at)

        _stopped_by = d.pop("stopped_by", UNSET)
        stopped_by: AuthorRef | Unset
        if isinstance(_stopped_by, Unset):
            stopped_by = UNSET
        else:
            stopped_by = AuthorRef.from_dict(_stopped_by)

        deployment = cls(
            created_at=created_at,
            download_now=download_now,
            everywhere=everywhere,
            follows_latest=follows_latest,
            id=id,
            item_count=item_count,
            kind=kind,
            location_ids=location_ids,
            name=name,
            priority=priority,
            screen_ids=screen_ids,
            showing_on=showing_on,
            starts_at=starts_at,
            state=state,
            wall_ids=wall_ids,
            schema=schema,
            content=content,
            created_by=created_by,
            ends_at=ends_at,
            playlist=playlist,
            ready_on=ready_on,
            review=review,
            schedule=schedule,
            screens=screens,
            stopped_at=stopped_at,
            stopped_by=stopped_by,
        )

        return deployment
