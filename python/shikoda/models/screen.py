from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..models.screen_controls_type_0_item import ScreenControlsType0Item
from ..models.screen_key_level import ScreenKeyLevel
from ..models.screen_rotation import ScreenRotation
from ..models.screen_status import ScreenStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.deployment_ref import DeploymentRef


T = TypeVar("T", bound="Screen")


@_attrs_define
class Screen:
    """
    Attributes:
        controls (list[ScreenControlsType0Item] | None):
        created_at (datetime.datetime):
        has_playlist (bool):
        id (str):
        name (str):
        online (bool): Its player is connected now; it goes false within seconds of the player going away
        organization_id (UUID):
        rotation (ScreenRotation): How far its player turns the picture clockwise, in degrees
        status (ScreenStatus): pending: waiting for a player to type its pairing key
        tags (list[str] | None): Graph playlists' screen_tag conditions match these
        schema (str | Unset): A URL to the JSON Schema for this object.
        app_version (str | Unset):
        audience_per_hour (int | Unset): About how many people can see it in an hour while open
        capabilities (Any | Unset): From its last heartbeat
        clone_suspected_at (datetime.datetime | Unset):
        deployment (DeploymentRef | Unset):
        device_id (str | Unset):
        device_info (Any | Unset):
        host (Any | Unset):
        host_at (datetime.datetime | Unset): When it reported it
        hub_id (UUID | Unset): The hub its player goes through
        key_level (ScreenKeyLevel | Unset): Where its player keeps its private key
        last_seen_at (datetime.datetime | Unset):
        location_id (UUID | Unset):
        logs_at (datetime.datetime | Unset): When its player last sent its log (get-screen-logs)
        pairing_key_expires_at (datetime.datetime | Unset):
        playing (Any | Unset): What it was playing at its last heartbeat
        public_network (Any | Unset): ip, ipVersion, hostname (reverse DNS), asn, org (the provider), prefix, country
        screenshot_at (datetime.datetime | Unset): When its latest screenshot was taken
        size_inches (float | Unset): The display's diagonal, in inches
    """

    controls: list[ScreenControlsType0Item] | None
    created_at: datetime.datetime
    has_playlist: bool
    id: str
    name: str
    online: bool
    organization_id: UUID
    rotation: ScreenRotation
    status: ScreenStatus
    tags: list[str] | None
    schema: str | Unset = UNSET
    app_version: str | Unset = UNSET
    audience_per_hour: int | Unset = UNSET
    capabilities: Any | Unset = UNSET
    clone_suspected_at: datetime.datetime | Unset = UNSET
    deployment: DeploymentRef | Unset = UNSET
    device_id: str | Unset = UNSET
    device_info: Any | Unset = UNSET
    host: Any | Unset = UNSET
    host_at: datetime.datetime | Unset = UNSET
    hub_id: UUID | Unset = UNSET
    key_level: ScreenKeyLevel | Unset = UNSET
    last_seen_at: datetime.datetime | Unset = UNSET
    location_id: UUID | Unset = UNSET
    logs_at: datetime.datetime | Unset = UNSET
    pairing_key_expires_at: datetime.datetime | Unset = UNSET
    playing: Any | Unset = UNSET
    public_network: Any | Unset = UNSET
    screenshot_at: datetime.datetime | Unset = UNSET
    size_inches: float | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        controls: list[str] | None
        if isinstance(self.controls, list):
            controls = []
            for controls_type_0_item_data in self.controls:
                controls_type_0_item = controls_type_0_item_data.value
                controls.append(controls_type_0_item)

        else:
            controls = self.controls

        created_at = self.created_at.isoformat()

        has_playlist = self.has_playlist

        id = self.id

        name = self.name

        online = self.online

        organization_id = str(self.organization_id)

        rotation = self.rotation.value

        status = self.status.value

        tags: list[str] | None
        if isinstance(self.tags, list):
            tags = self.tags

        else:
            tags = self.tags

        schema = self.schema

        app_version = self.app_version

        audience_per_hour = self.audience_per_hour

        capabilities = self.capabilities

        clone_suspected_at: str | Unset = UNSET
        if not isinstance(self.clone_suspected_at, Unset):
            clone_suspected_at = self.clone_suspected_at.isoformat()

        deployment: dict[str, Any] | Unset = UNSET
        if not isinstance(self.deployment, Unset):
            deployment = self.deployment.to_dict()

        device_id = self.device_id

        device_info = self.device_info

        host = self.host

        host_at: str | Unset = UNSET
        if not isinstance(self.host_at, Unset):
            host_at = self.host_at.isoformat()

        hub_id: str | Unset = UNSET
        if not isinstance(self.hub_id, Unset):
            hub_id = str(self.hub_id)

        key_level: str | Unset = UNSET
        if not isinstance(self.key_level, Unset):
            key_level = self.key_level.value

        last_seen_at: str | Unset = UNSET
        if not isinstance(self.last_seen_at, Unset):
            last_seen_at = self.last_seen_at.isoformat()

        location_id: str | Unset = UNSET
        if not isinstance(self.location_id, Unset):
            location_id = str(self.location_id)

        logs_at: str | Unset = UNSET
        if not isinstance(self.logs_at, Unset):
            logs_at = self.logs_at.isoformat()

        pairing_key_expires_at: str | Unset = UNSET
        if not isinstance(self.pairing_key_expires_at, Unset):
            pairing_key_expires_at = self.pairing_key_expires_at.isoformat()

        playing = self.playing

        public_network = self.public_network

        screenshot_at: str | Unset = UNSET
        if not isinstance(self.screenshot_at, Unset):
            screenshot_at = self.screenshot_at.isoformat()

        size_inches = self.size_inches

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "controls": controls,
                "created_at": created_at,
                "has_playlist": has_playlist,
                "id": id,
                "name": name,
                "online": online,
                "organization_id": organization_id,
                "rotation": rotation,
                "status": status,
                "tags": tags,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if app_version is not UNSET:
            field_dict["app_version"] = app_version
        if audience_per_hour is not UNSET:
            field_dict["audience_per_hour"] = audience_per_hour
        if capabilities is not UNSET:
            field_dict["capabilities"] = capabilities
        if clone_suspected_at is not UNSET:
            field_dict["clone_suspected_at"] = clone_suspected_at
        if deployment is not UNSET:
            field_dict["deployment"] = deployment
        if device_id is not UNSET:
            field_dict["device_id"] = device_id
        if device_info is not UNSET:
            field_dict["device_info"] = device_info
        if host is not UNSET:
            field_dict["host"] = host
        if host_at is not UNSET:
            field_dict["host_at"] = host_at
        if hub_id is not UNSET:
            field_dict["hub_id"] = hub_id
        if key_level is not UNSET:
            field_dict["key_level"] = key_level
        if last_seen_at is not UNSET:
            field_dict["last_seen_at"] = last_seen_at
        if location_id is not UNSET:
            field_dict["location_id"] = location_id
        if logs_at is not UNSET:
            field_dict["logs_at"] = logs_at
        if pairing_key_expires_at is not UNSET:
            field_dict["pairing_key_expires_at"] = pairing_key_expires_at
        if playing is not UNSET:
            field_dict["playing"] = playing
        if public_network is not UNSET:
            field_dict["public_network"] = public_network
        if screenshot_at is not UNSET:
            field_dict["screenshot_at"] = screenshot_at
        if size_inches is not UNSET:
            field_dict["size_inches"] = size_inches

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.deployment_ref import DeploymentRef  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_controls(data: object) -> list[ScreenControlsType0Item] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                controls_type_0 = []
                _controls_type_0 = data
                for controls_type_0_item_data in _controls_type_0:
                    controls_type_0_item = ScreenControlsType0Item(controls_type_0_item_data)

                    controls_type_0.append(controls_type_0_item)

                return controls_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ScreenControlsType0Item] | None, data)

        controls = _parse_controls(d.pop("controls"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        has_playlist = d.pop("has_playlist")

        id = d.pop("id")

        name = d.pop("name")

        online = d.pop("online")

        organization_id = UUID(d.pop("organization_id"))

        rotation = ScreenRotation(d.pop("rotation"))

        status = ScreenStatus(d.pop("status"))

        def _parse_tags(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                tags_type_0 = cast(list[str], data)

                return tags_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        tags = _parse_tags(d.pop("tags"))

        schema = d.pop("$schema", UNSET)

        app_version = d.pop("app_version", UNSET)

        audience_per_hour = d.pop("audience_per_hour", UNSET)

        capabilities = d.pop("capabilities", UNSET)

        _clone_suspected_at = d.pop("clone_suspected_at", UNSET)
        clone_suspected_at: datetime.datetime | Unset
        if isinstance(_clone_suspected_at, Unset):
            clone_suspected_at = UNSET
        else:
            clone_suspected_at = datetime.datetime.fromisoformat(_clone_suspected_at)

        _deployment = d.pop("deployment", UNSET)
        deployment: DeploymentRef | Unset
        if isinstance(_deployment, Unset):
            deployment = UNSET
        else:
            deployment = DeploymentRef.from_dict(_deployment)

        device_id = d.pop("device_id", UNSET)

        device_info = d.pop("device_info", UNSET)

        host = d.pop("host", UNSET)

        _host_at = d.pop("host_at", UNSET)
        host_at: datetime.datetime | Unset
        if isinstance(_host_at, Unset):
            host_at = UNSET
        else:
            host_at = datetime.datetime.fromisoformat(_host_at)

        _hub_id = d.pop("hub_id", UNSET)
        hub_id: UUID | Unset
        if isinstance(_hub_id, Unset):
            hub_id = UNSET
        else:
            hub_id = UUID(_hub_id)

        _key_level = d.pop("key_level", UNSET)
        key_level: ScreenKeyLevel | Unset
        if isinstance(_key_level, Unset):
            key_level = UNSET
        else:
            key_level = ScreenKeyLevel(_key_level)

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

        _logs_at = d.pop("logs_at", UNSET)
        logs_at: datetime.datetime | Unset
        if isinstance(_logs_at, Unset):
            logs_at = UNSET
        else:
            logs_at = datetime.datetime.fromisoformat(_logs_at)

        _pairing_key_expires_at = d.pop("pairing_key_expires_at", UNSET)
        pairing_key_expires_at: datetime.datetime | Unset
        if isinstance(_pairing_key_expires_at, Unset):
            pairing_key_expires_at = UNSET
        else:
            pairing_key_expires_at = datetime.datetime.fromisoformat(_pairing_key_expires_at)

        playing = d.pop("playing", UNSET)

        public_network = d.pop("public_network", UNSET)

        _screenshot_at = d.pop("screenshot_at", UNSET)
        screenshot_at: datetime.datetime | Unset
        if isinstance(_screenshot_at, Unset):
            screenshot_at = UNSET
        else:
            screenshot_at = datetime.datetime.fromisoformat(_screenshot_at)

        size_inches = d.pop("size_inches", UNSET)

        screen = cls(
            controls=controls,
            created_at=created_at,
            has_playlist=has_playlist,
            id=id,
            name=name,
            online=online,
            organization_id=organization_id,
            rotation=rotation,
            status=status,
            tags=tags,
            schema=schema,
            app_version=app_version,
            audience_per_hour=audience_per_hour,
            capabilities=capabilities,
            clone_suspected_at=clone_suspected_at,
            deployment=deployment,
            device_id=device_id,
            device_info=device_info,
            host=host,
            host_at=host_at,
            hub_id=hub_id,
            key_level=key_level,
            last_seen_at=last_seen_at,
            location_id=location_id,
            logs_at=logs_at,
            pairing_key_expires_at=pairing_key_expires_at,
            playing=playing,
            public_network=public_network,
            screenshot_at=screenshot_at,
            size_inches=size_inches,
        )

        return screen
