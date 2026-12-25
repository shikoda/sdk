from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.transition_from import TransitionFrom
from ..models.transition_type import TransitionType
from ..types import UNSET, Unset

T = TypeVar("T", bound="Transition")


@_attrs_define
class Transition:
    """
    Attributes:
        type_ (TransitionType): slide pushes the item before out, cover comes in over it, wipe uncovers the new one with
            a straight edge, fade-color fades to a colour and then to the item. random: a fade, slide, zoom, cover or wipe
            from any side, picked each time on the screen (screens playing in step pick the same). Players before 0.12.0
            fade instead of cover, wipe, fade-color and random
        color (str | Unset): fade-color: the colour it goes through (default #000000)
        duration_ms (int | Unset): 100–3000; default: the playlist's, else 400. Cuts take none
        from_ (TransitionFrom | Unset): slide, cover and wipe: the side it comes in from (default right). Players before
            0.12.0 always slide from the right
    """

    type_: TransitionType
    color: str | Unset = UNSET
    duration_ms: int | Unset = UNSET
    from_: TransitionFrom | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_.value

        color = self.color

        duration_ms = self.duration_ms

        from_: str | Unset = UNSET
        if not isinstance(self.from_, Unset):
            from_ = self.from_.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "type": type_,
            }
        )
        if color is not UNSET:
            field_dict["color"] = color
        if duration_ms is not UNSET:
            field_dict["duration_ms"] = duration_ms
        if from_ is not UNSET:
            field_dict["from"] = from_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = TransitionType(d.pop("type"))

        color = d.pop("color", UNSET)

        duration_ms = d.pop("duration_ms", UNSET)

        _from_ = d.pop("from", UNSET)
        from_: TransitionFrom | Unset
        if isinstance(_from_, Unset):
            from_ = UNSET
        else:
            from_ = TransitionFrom(_from_)

        transition = cls(
            type_=type_,
            color=color,
            duration_ms=duration_ms,
            from_=from_,
        )

        return transition
