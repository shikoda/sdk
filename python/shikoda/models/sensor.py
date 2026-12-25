from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="Sensor")


@_attrs_define
class Sensor:
    """
    Attributes:
        created_at (datetime.datetime):
        id (UUID):
        location_id (UUID):
        name (str):
        screen_ids (list[str] | None): The screens its people can see; empty: every screen at the location without a
            sensor of its own
        schema (str | Unset): A URL to the JSON Schema for this object.
        last_error (str | Unset): What was wrong with its last request
        last_seen_at (datetime.datetime | Unset): When counts last arrived
        url (str | Unset): Where its device posts counts. Only when made: keep it secret
    """

    created_at: datetime.datetime
    id: UUID
    location_id: UUID
    name: str
    screen_ids: list[str] | None
    schema: str | Unset = UNSET
    last_error: str | Unset = UNSET
    last_seen_at: datetime.datetime | Unset = UNSET
    url: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        created_at = self.created_at.isoformat()

        id = str(self.id)

        location_id = str(self.location_id)

        name = self.name

        screen_ids: list[str] | None
        if isinstance(self.screen_ids, list):
            screen_ids = self.screen_ids

        else:
            screen_ids = self.screen_ids

        schema = self.schema

        last_error = self.last_error

        last_seen_at: str | Unset = UNSET
        if not isinstance(self.last_seen_at, Unset):
            last_seen_at = self.last_seen_at.isoformat()

        url = self.url

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "created_at": created_at,
                "id": id,
                "location_id": location_id,
                "name": name,
                "screen_ids": screen_ids,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if last_error is not UNSET:
            field_dict["last_error"] = last_error
        if last_seen_at is not UNSET:
            field_dict["last_seen_at"] = last_seen_at
        if url is not UNSET:
            field_dict["url"] = url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        id = UUID(d.pop("id"))

        location_id = UUID(d.pop("location_id"))

        name = d.pop("name")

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

        schema = d.pop("$schema", UNSET)

        last_error = d.pop("last_error", UNSET)

        _last_seen_at = d.pop("last_seen_at", UNSET)
        last_seen_at: datetime.datetime | Unset
        if isinstance(_last_seen_at, Unset):
            last_seen_at = UNSET
        else:
            last_seen_at = datetime.datetime.fromisoformat(_last_seen_at)

        url = d.pop("url", UNSET)

        sensor = cls(
            created_at=created_at,
            id=id,
            location_id=location_id,
            name=name,
            screen_ids=screen_ids,
            schema=schema,
            last_error=last_error,
            last_seen_at=last_seen_at,
            url=url,
        )

        return sensor
