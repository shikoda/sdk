from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.deployment_download_state import DeploymentDownloadState
from ..types import UNSET, Unset

T = TypeVar("T", bound="DeploymentDownload")


@_attrs_define
class DeploymentDownload:
    """
    Attributes:
        bytes_ (int):
        bytes_done (int):
        files (int):
        files_done (int):
        state (DeploymentDownloadState):
        at (datetime.datetime | Unset):
        downloads_at (datetime.datetime | Unset):
        error (str | Unset):
        ready_at (datetime.datetime | Unset):
    """

    bytes_: int
    bytes_done: int
    files: int
    files_done: int
    state: DeploymentDownloadState
    at: datetime.datetime | Unset = UNSET
    downloads_at: datetime.datetime | Unset = UNSET
    error: str | Unset = UNSET
    ready_at: datetime.datetime | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        bytes_ = self.bytes_

        bytes_done = self.bytes_done

        files = self.files

        files_done = self.files_done

        state = self.state.value

        at: str | Unset = UNSET
        if not isinstance(self.at, Unset):
            at = self.at.isoformat()

        downloads_at: str | Unset = UNSET
        if not isinstance(self.downloads_at, Unset):
            downloads_at = self.downloads_at.isoformat()

        error = self.error

        ready_at: str | Unset = UNSET
        if not isinstance(self.ready_at, Unset):
            ready_at = self.ready_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "bytes": bytes_,
                "bytes_done": bytes_done,
                "files": files,
                "files_done": files_done,
                "state": state,
            }
        )
        if at is not UNSET:
            field_dict["at"] = at
        if downloads_at is not UNSET:
            field_dict["downloads_at"] = downloads_at
        if error is not UNSET:
            field_dict["error"] = error
        if ready_at is not UNSET:
            field_dict["ready_at"] = ready_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        bytes_ = d.pop("bytes")

        bytes_done = d.pop("bytes_done")

        files = d.pop("files")

        files_done = d.pop("files_done")

        state = DeploymentDownloadState(d.pop("state"))

        _at = d.pop("at", UNSET)
        at: datetime.datetime | Unset
        if isinstance(_at, Unset):
            at = UNSET
        else:
            at = datetime.datetime.fromisoformat(_at)

        _downloads_at = d.pop("downloads_at", UNSET)
        downloads_at: datetime.datetime | Unset
        if isinstance(_downloads_at, Unset):
            downloads_at = UNSET
        else:
            downloads_at = datetime.datetime.fromisoformat(_downloads_at)

        error = d.pop("error", UNSET)

        _ready_at = d.pop("ready_at", UNSET)
        ready_at: datetime.datetime | Unset
        if isinstance(_ready_at, Unset):
            ready_at = UNSET
        else:
            ready_at = datetime.datetime.fromisoformat(_ready_at)

        deployment_download = cls(
            bytes_=bytes_,
            bytes_done=bytes_done,
            files=files,
            files_done=files_done,
            state=state,
            at=at,
            downloads_at=downloads_at,
            error=error,
            ready_at=ready_at,
        )

        return deployment_download
