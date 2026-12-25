from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.limits import Limits


T = TypeVar("T", bound="UsageOutputBody")


@_attrs_define
class UsageOutputBody:
    """
    Attributes:
        limits (Limits):
        locations (int):
        people (int): The owner, members and invitations still open
        people_active (int): People who used Shikoda in the last 10 minutes
        screens (int): Not revoked
        screens_offline (int): Paired screens seen before whose player isn't connected now
        screens_online (int): Screens whose player is connected now
        storage_bytes (int): Content and data, as in get-storage
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    limits: Limits
    locations: int
    people: int
    people_active: int
    screens: int
    screens_offline: int
    screens_online: int
    storage_bytes: int
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        limits = self.limits.to_dict()

        locations = self.locations

        people = self.people

        people_active = self.people_active

        screens = self.screens

        screens_offline = self.screens_offline

        screens_online = self.screens_online

        storage_bytes = self.storage_bytes

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "limits": limits,
                "locations": locations,
                "people": people,
                "people_active": people_active,
                "screens": screens,
                "screens_offline": screens_offline,
                "screens_online": screens_online,
                "storage_bytes": storage_bytes,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.limits import Limits  # noqa: PLC0415

        d = dict(src_dict)
        limits = Limits.from_dict(d.pop("limits"))

        locations = d.pop("locations")

        people = d.pop("people")

        people_active = d.pop("people_active")

        screens = d.pop("screens")

        screens_offline = d.pop("screens_offline")

        screens_online = d.pop("screens_online")

        storage_bytes = d.pop("storage_bytes")

        schema = d.pop("$schema", UNSET)

        usage_output_body = cls(
            limits=limits,
            locations=locations,
            people=people,
            people_active=people_active,
            screens=screens,
            screens_offline=screens_offline,
            screens_online=screens_online,
            storage_bytes=storage_bytes,
            schema=schema,
        )

        return usage_output_body
