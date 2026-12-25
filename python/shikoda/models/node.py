from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.node_fit import NodeFit
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.position import Position
    from ..models.sound import Sound


T = TypeVar("T", bound="Node")


@_attrs_define
class Node:
    """
    Attributes:
        content_id (str):
        ad_break (bool | Unset): An ad break: a paid ad plays in its place when there is one, else this content. Needs a
            duration of 5 to 60 seconds and the organization's paid ads on
        audio (Sound | Unset):
        content_version (int | Unset): The content's version when saved; set by the API
        duration_ms (int | Unset):
        fit (NodeFit | Unset):
        id (str | Unset): Stable within the playlist; new nodes get one. Not "start" or "end"
        muted (bool | Unset): Videos: default true
        position (Position | Unset):
    """

    content_id: str
    ad_break: bool | Unset = UNSET
    audio: Sound | Unset = UNSET
    content_version: int | Unset = UNSET
    duration_ms: int | Unset = UNSET
    fit: NodeFit | Unset = UNSET
    id: str | Unset = UNSET
    muted: bool | Unset = UNSET
    position: Position | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        content_id = self.content_id

        ad_break = self.ad_break

        audio: dict[str, Any] | Unset = UNSET
        if not isinstance(self.audio, Unset):
            audio = self.audio.to_dict()

        content_version = self.content_version

        duration_ms = self.duration_ms

        fit: str | Unset = UNSET
        if not isinstance(self.fit, Unset):
            fit = self.fit.value

        id = self.id

        muted = self.muted

        position: dict[str, Any] | Unset = UNSET
        if not isinstance(self.position, Unset):
            position = self.position.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "content_id": content_id,
            }
        )
        if ad_break is not UNSET:
            field_dict["ad_break"] = ad_break
        if audio is not UNSET:
            field_dict["audio"] = audio
        if content_version is not UNSET:
            field_dict["content_version"] = content_version
        if duration_ms is not UNSET:
            field_dict["duration_ms"] = duration_ms
        if fit is not UNSET:
            field_dict["fit"] = fit
        if id is not UNSET:
            field_dict["id"] = id
        if muted is not UNSET:
            field_dict["muted"] = muted
        if position is not UNSET:
            field_dict["position"] = position

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.position import Position  # noqa: PLC0415
        from ..models.sound import Sound  # noqa: PLC0415

        d = dict(src_dict)
        content_id = d.pop("content_id")

        ad_break = d.pop("ad_break", UNSET)

        _audio = d.pop("audio", UNSET)
        audio: Sound | Unset
        if isinstance(_audio, Unset):
            audio = UNSET
        else:
            audio = Sound.from_dict(_audio)

        content_version = d.pop("content_version", UNSET)

        duration_ms = d.pop("duration_ms", UNSET)

        _fit = d.pop("fit", UNSET)
        fit: NodeFit | Unset
        if isinstance(_fit, Unset):
            fit = UNSET
        else:
            fit = NodeFit(_fit)

        id = d.pop("id", UNSET)

        muted = d.pop("muted", UNSET)

        _position = d.pop("position", UNSET)
        position: Position | Unset
        if isinstance(_position, Unset):
            position = UNSET
        else:
            position = Position.from_dict(_position)

        node = cls(
            content_id=content_id,
            ad_break=ad_break,
            audio=audio,
            content_version=content_version,
            duration_ms=duration_ms,
            fit=fit,
            id=id,
            muted=muted,
            position=position,
        )

        return node
