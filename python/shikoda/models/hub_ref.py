from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.location_ref import LocationRef


T = TypeVar("T", bound="HubRef")


@_attrs_define
class HubRef:
    """
    Attributes:
        id (UUID):
        name (str):
        last_seen_at (datetime.datetime | Unset):
        location (LocationRef | Unset):
        offline_since (datetime.datetime | Unset): Absent while it's online
    """

    id: UUID
    name: str
    last_seen_at: datetime.datetime | Unset = UNSET
    location: LocationRef | Unset = UNSET
    offline_since: datetime.datetime | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        name = self.name

        last_seen_at: str | Unset = UNSET
        if not isinstance(self.last_seen_at, Unset):
            last_seen_at = self.last_seen_at.isoformat()

        location: dict[str, Any] | Unset = UNSET
        if not isinstance(self.location, Unset):
            location = self.location.to_dict()

        offline_since: str | Unset = UNSET
        if not isinstance(self.offline_since, Unset):
            offline_since = self.offline_since.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "name": name,
            }
        )
        if last_seen_at is not UNSET:
            field_dict["last_seen_at"] = last_seen_at
        if location is not UNSET:
            field_dict["location"] = location
        if offline_since is not UNSET:
            field_dict["offline_since"] = offline_since

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.location_ref import LocationRef  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        name = d.pop("name")

        _last_seen_at = d.pop("last_seen_at", UNSET)
        last_seen_at: datetime.datetime | Unset
        if isinstance(_last_seen_at, Unset):
            last_seen_at = UNSET
        else:
            last_seen_at = datetime.datetime.fromisoformat(_last_seen_at)

        _location = d.pop("location", UNSET)
        location: LocationRef | Unset
        if isinstance(_location, Unset):
            location = UNSET
        else:
            location = LocationRef.from_dict(_location)

        _offline_since = d.pop("offline_since", UNSET)
        offline_since: datetime.datetime | Unset
        if isinstance(_offline_since, Unset):
            offline_since = UNSET
        else:
            offline_since = datetime.datetime.fromisoformat(_offline_since)

        hub_ref = cls(
            id=id,
            name=name,
            last_seen_at=last_seen_at,
            location=location,
            offline_since=offline_since,
        )

        return hub_ref
