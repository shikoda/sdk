from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.deployment_download import DeploymentDownload
    from ..models.deployment_ref import DeploymentRef


T = TypeVar("T", bound="DeploymentScreen")


@_attrs_define
class DeploymentScreen:
    """
    Attributes:
        id (str):
        name (str):
        showing (bool): It shows this deployment now
        download (DeploymentDownload | Unset):
        instead (DeploymentRef | Unset):
        location_id (UUID | Unset):
    """

    id: str
    name: str
    showing: bool
    download: DeploymentDownload | Unset = UNSET
    instead: DeploymentRef | Unset = UNSET
    location_id: UUID | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        showing = self.showing

        download: dict[str, Any] | Unset = UNSET
        if not isinstance(self.download, Unset):
            download = self.download.to_dict()

        instead: dict[str, Any] | Unset = UNSET
        if not isinstance(self.instead, Unset):
            instead = self.instead.to_dict()

        location_id: str | Unset = UNSET
        if not isinstance(self.location_id, Unset):
            location_id = str(self.location_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "name": name,
                "showing": showing,
            }
        )
        if download is not UNSET:
            field_dict["download"] = download
        if instead is not UNSET:
            field_dict["instead"] = instead
        if location_id is not UNSET:
            field_dict["location_id"] = location_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.deployment_download import DeploymentDownload  # noqa: PLC0415
        from ..models.deployment_ref import DeploymentRef  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        showing = d.pop("showing")

        _download = d.pop("download", UNSET)
        download: DeploymentDownload | Unset
        if isinstance(_download, Unset):
            download = UNSET
        else:
            download = DeploymentDownload.from_dict(_download)

        _instead = d.pop("instead", UNSET)
        instead: DeploymentRef | Unset
        if isinstance(_instead, Unset):
            instead = UNSET
        else:
            instead = DeploymentRef.from_dict(_instead)

        _location_id = d.pop("location_id", UNSET)
        location_id: UUID | Unset
        if isinstance(_location_id, Unset):
            location_id = UNSET
        else:
            location_id = UUID(_location_id)

        deployment_screen = cls(
            id=id,
            name=name,
            showing=showing,
            download=download,
            instead=instead,
            location_id=location_id,
        )

        return deployment_screen
