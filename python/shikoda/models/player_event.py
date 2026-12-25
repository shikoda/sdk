from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.player_event_kind import PlayerEventKind
from ..types import UNSET, Unset

T = TypeVar("T", bound="PlayerEvent")


@_attrs_define
class PlayerEvent:
    """
    Attributes:
        at (datetime.datetime):
        id (UUID):
        kind (PlayerEventKind):
        screen_id (str):
        screen_name (str):
        error (str | Unset): update_failed: why, in the device's words
        from_ (str | Unset): updated: the version before
        location_id (UUID | Unset):
        stops (int | Unset): stopping: how many times in a row
        to (str | Unset): updated: the version after
        version (str | Unset): update_failed: the version it stayed on
    """

    at: datetime.datetime
    id: UUID
    kind: PlayerEventKind
    screen_id: str
    screen_name: str
    error: str | Unset = UNSET
    from_: str | Unset = UNSET
    location_id: UUID | Unset = UNSET
    stops: int | Unset = UNSET
    to: str | Unset = UNSET
    version: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        at = self.at.isoformat()

        id = str(self.id)

        kind = self.kind.value

        screen_id = self.screen_id

        screen_name = self.screen_name

        error = self.error

        from_ = self.from_

        location_id: str | Unset = UNSET
        if not isinstance(self.location_id, Unset):
            location_id = str(self.location_id)

        stops = self.stops

        to = self.to

        version = self.version

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "at": at,
                "id": id,
                "kind": kind,
                "screen_id": screen_id,
                "screen_name": screen_name,
            }
        )
        if error is not UNSET:
            field_dict["error"] = error
        if from_ is not UNSET:
            field_dict["from"] = from_
        if location_id is not UNSET:
            field_dict["location_id"] = location_id
        if stops is not UNSET:
            field_dict["stops"] = stops
        if to is not UNSET:
            field_dict["to"] = to
        if version is not UNSET:
            field_dict["version"] = version

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        at = datetime.datetime.fromisoformat(d.pop("at"))

        id = UUID(d.pop("id"))

        kind = PlayerEventKind(d.pop("kind"))

        screen_id = d.pop("screen_id")

        screen_name = d.pop("screen_name")

        error = d.pop("error", UNSET)

        from_ = d.pop("from", UNSET)

        _location_id = d.pop("location_id", UNSET)
        location_id: UUID | Unset
        if isinstance(_location_id, Unset):
            location_id = UNSET
        else:
            location_id = UUID(_location_id)

        stops = d.pop("stops", UNSET)

        to = d.pop("to", UNSET)

        version = d.pop("version", UNSET)

        player_event = cls(
            at=at,
            id=id,
            kind=kind,
            screen_id=screen_id,
            screen_name=screen_name,
            error=error,
            from_=from_,
            location_id=location_id,
            stops=stops,
            to=to,
            version=version,
        )

        return player_event
