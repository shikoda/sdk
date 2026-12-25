from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.crop import Crop


T = TypeVar("T", bound="ImageEdits")


@_attrs_define
class ImageEdits:
    """
    Attributes:
        brightness (int | Unset): -100 (black) to 100 (twice as bright); 0: as the original
        crop (Crop | Unset):
        saturation (int | Unset): -100 (grey) to 100 (twice as saturated); 0: as the original
    """

    brightness: int | Unset = UNSET
    crop: Crop | Unset = UNSET
    saturation: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        brightness = self.brightness

        crop: dict[str, Any] | Unset = UNSET
        if not isinstance(self.crop, Unset):
            crop = self.crop.to_dict()

        saturation = self.saturation

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if brightness is not UNSET:
            field_dict["brightness"] = brightness
        if crop is not UNSET:
            field_dict["crop"] = crop
        if saturation is not UNSET:
            field_dict["saturation"] = saturation

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.crop import Crop  # noqa: PLC0415

        d = dict(src_dict)
        brightness = d.pop("brightness", UNSET)

        _crop = d.pop("crop", UNSET)
        crop: Crop | Unset
        if isinstance(_crop, Unset):
            crop = UNSET
        else:
            crop = Crop.from_dict(_crop)

        saturation = d.pop("saturation", UNSET)

        image_edits = cls(
            brightness=brightness,
            crop=crop,
            saturation=saturation,
        )

        return image_edits
