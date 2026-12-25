from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.playlist_item_fit import PlaylistItemFit
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.playlist_item_content import PlaylistItemContent
    from ..models.sound import Sound
    from ..models.transition import Transition
    from ..models.window import Window


T = TypeVar("T", bound="PlaylistItem")


@_attrs_define
class PlaylistItem:
    """
    Attributes:
        content_id (str):
        ad_break (bool | Unset): An ad break: a paid ad plays in its place when there is one, else this content. Needs a
            duration of 5 to 60 seconds and the organization's paid ads on
        audio (Sound | Unset):
        audio_content (PlaylistItemContent | Unset):
        content (PlaylistItemContent | Unset):
        content_version (int | Unset): The content's version when saved; set by the API
        duration_ms (int | Unset):
        fit (PlaylistItemFit | Unset):
        id (str | Unset):
        muted (bool | Unset): Videos: default true
        shows_for_ms (int | Unset):
        transition (Transition | Unset):
        window (Window | Unset):
    """

    content_id: str
    ad_break: bool | Unset = UNSET
    audio: Sound | Unset = UNSET
    audio_content: PlaylistItemContent | Unset = UNSET
    content: PlaylistItemContent | Unset = UNSET
    content_version: int | Unset = UNSET
    duration_ms: int | Unset = UNSET
    fit: PlaylistItemFit | Unset = UNSET
    id: str | Unset = UNSET
    muted: bool | Unset = UNSET
    shows_for_ms: int | Unset = UNSET
    transition: Transition | Unset = UNSET
    window: Window | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        content_id = self.content_id

        ad_break = self.ad_break

        audio: dict[str, Any] | Unset = UNSET
        if not isinstance(self.audio, Unset):
            audio = self.audio.to_dict()

        audio_content: dict[str, Any] | Unset = UNSET
        if not isinstance(self.audio_content, Unset):
            audio_content = self.audio_content.to_dict()

        content: dict[str, Any] | Unset = UNSET
        if not isinstance(self.content, Unset):
            content = self.content.to_dict()

        content_version = self.content_version

        duration_ms = self.duration_ms

        fit: str | Unset = UNSET
        if not isinstance(self.fit, Unset):
            fit = self.fit.value

        id = self.id

        muted = self.muted

        shows_for_ms = self.shows_for_ms

        transition: dict[str, Any] | Unset = UNSET
        if not isinstance(self.transition, Unset):
            transition = self.transition.to_dict()

        window: dict[str, Any] | Unset = UNSET
        if not isinstance(self.window, Unset):
            window = self.window.to_dict()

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
        if audio_content is not UNSET:
            field_dict["audio_content"] = audio_content
        if content is not UNSET:
            field_dict["content"] = content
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
        if shows_for_ms is not UNSET:
            field_dict["shows_for_ms"] = shows_for_ms
        if transition is not UNSET:
            field_dict["transition"] = transition
        if window is not UNSET:
            field_dict["window"] = window

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.playlist_item_content import PlaylistItemContent  # noqa: PLC0415
        from ..models.sound import Sound  # noqa: PLC0415
        from ..models.transition import Transition  # noqa: PLC0415
        from ..models.window import Window  # noqa: PLC0415

        d = dict(src_dict)
        content_id = d.pop("content_id")

        ad_break = d.pop("ad_break", UNSET)

        _audio = d.pop("audio", UNSET)
        audio: Sound | Unset
        if isinstance(_audio, Unset):
            audio = UNSET
        else:
            audio = Sound.from_dict(_audio)

        _audio_content = d.pop("audio_content", UNSET)
        audio_content: PlaylistItemContent | Unset
        if isinstance(_audio_content, Unset):
            audio_content = UNSET
        else:
            audio_content = PlaylistItemContent.from_dict(_audio_content)

        _content = d.pop("content", UNSET)
        content: PlaylistItemContent | Unset
        if isinstance(_content, Unset):
            content = UNSET
        else:
            content = PlaylistItemContent.from_dict(_content)

        content_version = d.pop("content_version", UNSET)

        duration_ms = d.pop("duration_ms", UNSET)

        _fit = d.pop("fit", UNSET)
        fit: PlaylistItemFit | Unset
        if isinstance(_fit, Unset):
            fit = UNSET
        else:
            fit = PlaylistItemFit(_fit)

        id = d.pop("id", UNSET)

        muted = d.pop("muted", UNSET)

        shows_for_ms = d.pop("shows_for_ms", UNSET)

        _transition = d.pop("transition", UNSET)
        transition: Transition | Unset
        if isinstance(_transition, Unset):
            transition = UNSET
        else:
            transition = Transition.from_dict(_transition)

        _window = d.pop("window", UNSET)
        window: Window | Unset
        if isinstance(_window, Unset):
            window = UNSET
        else:
            window = Window.from_dict(_window)

        playlist_item = cls(
            content_id=content_id,
            ad_break=ad_break,
            audio=audio,
            audio_content=audio_content,
            content=content,
            content_version=content_version,
            duration_ms=duration_ms,
            fit=fit,
            id=id,
            muted=muted,
            shows_for_ms=shows_for_ms,
            transition=transition,
            window=window,
        )

        return playlist_item
