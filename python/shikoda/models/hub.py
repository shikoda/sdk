from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..models.hub_status import HubStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.hub_screen import HubScreen


T = TypeVar("T", bound="Hub")


@_attrs_define
class Hub:
    """
    Attributes:
        addresses (list[str] | None): Where players on its network reach it
        created_at (datetime.datetime):
        id (UUID):
        name (str):
        online (bool): It reported in the last 2 minutes
        organization_id (UUID):
        screen_count (int):
        status (HubStatus): pending: waiting for its pairing key
        schema (str | Unset): A URL to the JSON Schema for this object.
        last_seen_at (datetime.datetime | Unset):
        location_id (UUID | Unset):
        pairing_key_expires_at (datetime.datetime | Unset): While a pairing key is waiting
        screens (list[HubScreen] | None | Unset):
        sync (Any | Unset):
        version (str | Unset):
    """

    addresses: list[str] | None
    created_at: datetime.datetime
    id: UUID
    name: str
    online: bool
    organization_id: UUID
    screen_count: int
    status: HubStatus
    schema: str | Unset = UNSET
    last_seen_at: datetime.datetime | Unset = UNSET
    location_id: UUID | Unset = UNSET
    pairing_key_expires_at: datetime.datetime | Unset = UNSET
    screens: list[HubScreen] | None | Unset = UNSET
    sync: Any | Unset = UNSET
    version: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        addresses: list[str] | None
        if isinstance(self.addresses, list):
            addresses = self.addresses

        else:
            addresses = self.addresses

        created_at = self.created_at.isoformat()

        id = str(self.id)

        name = self.name

        online = self.online

        organization_id = str(self.organization_id)

        screen_count = self.screen_count

        status = self.status.value

        schema = self.schema

        last_seen_at: str | Unset = UNSET
        if not isinstance(self.last_seen_at, Unset):
            last_seen_at = self.last_seen_at.isoformat()

        location_id: str | Unset = UNSET
        if not isinstance(self.location_id, Unset):
            location_id = str(self.location_id)

        pairing_key_expires_at: str | Unset = UNSET
        if not isinstance(self.pairing_key_expires_at, Unset):
            pairing_key_expires_at = self.pairing_key_expires_at.isoformat()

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

        sync = self.sync

        version = self.version

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "addresses": addresses,
                "created_at": created_at,
                "id": id,
                "name": name,
                "online": online,
                "organization_id": organization_id,
                "screen_count": screen_count,
                "status": status,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if last_seen_at is not UNSET:
            field_dict["last_seen_at"] = last_seen_at
        if location_id is not UNSET:
            field_dict["location_id"] = location_id
        if pairing_key_expires_at is not UNSET:
            field_dict["pairing_key_expires_at"] = pairing_key_expires_at
        if screens is not UNSET:
            field_dict["screens"] = screens
        if sync is not UNSET:
            field_dict["sync"] = sync
        if version is not UNSET:
            field_dict["version"] = version

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.hub_screen import HubScreen  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_addresses(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                addresses_type_0 = cast(list[str], data)

                return addresses_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        addresses = _parse_addresses(d.pop("addresses"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        id = UUID(d.pop("id"))

        name = d.pop("name")

        online = d.pop("online")

        organization_id = UUID(d.pop("organization_id"))

        screen_count = d.pop("screen_count")

        status = HubStatus(d.pop("status"))

        schema = d.pop("$schema", UNSET)

        _last_seen_at = d.pop("last_seen_at", UNSET)
        last_seen_at: datetime.datetime | Unset
        if isinstance(_last_seen_at, Unset):
            last_seen_at = UNSET
        else:
            last_seen_at = datetime.datetime.fromisoformat(_last_seen_at)

        _location_id = d.pop("location_id", UNSET)
        location_id: UUID | Unset
        if isinstance(_location_id, Unset):
            location_id = UNSET
        else:
            location_id = UUID(_location_id)

        _pairing_key_expires_at = d.pop("pairing_key_expires_at", UNSET)
        pairing_key_expires_at: datetime.datetime | Unset
        if isinstance(_pairing_key_expires_at, Unset):
            pairing_key_expires_at = UNSET
        else:
            pairing_key_expires_at = datetime.datetime.fromisoformat(_pairing_key_expires_at)

        def _parse_screens(data: object) -> list[HubScreen] | None | Unset:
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
                    screens_type_0_item = HubScreen.from_dict(screens_type_0_item_data)

                    screens_type_0.append(screens_type_0_item)

                return screens_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[HubScreen] | None | Unset, data)

        screens = _parse_screens(d.pop("screens", UNSET))

        sync = d.pop("sync", UNSET)

        version = d.pop("version", UNSET)

        hub = cls(
            addresses=addresses,
            created_at=created_at,
            id=id,
            name=name,
            online=online,
            organization_id=organization_id,
            screen_count=screen_count,
            status=status,
            schema=schema,
            last_seen_at=last_seen_at,
            location_id=location_id,
            pairing_key_expires_at=pairing_key_expires_at,
            screens=screens,
            sync=sync,
            version=version,
        )

        return hub
