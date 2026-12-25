from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.image_edits import ImageEdits
    from ..models.video_edits import VideoEdits


T = TypeVar("T", bound="ContentEdits")


@_attrs_define
class ContentEdits:
    """
    Attributes:
        schema (str | Unset): A URL to the JSON Schema for this object.
        image (ImageEdits | Unset):
        video (VideoEdits | Unset):
    """

    schema: str | Unset = UNSET
    image: ImageEdits | Unset = UNSET
    video: VideoEdits | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        schema = self.schema

        image: dict[str, Any] | Unset = UNSET
        if not isinstance(self.image, Unset):
            image = self.image.to_dict()

        video: dict[str, Any] | Unset = UNSET
        if not isinstance(self.video, Unset):
            video = self.video.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if image is not UNSET:
            field_dict["image"] = image
        if video is not UNSET:
            field_dict["video"] = video

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.image_edits import ImageEdits  # noqa: PLC0415
        from ..models.video_edits import VideoEdits  # noqa: PLC0415

        d = dict(src_dict)
        schema = d.pop("$schema", UNSET)

        _image = d.pop("image", UNSET)
        image: ImageEdits | Unset
        if isinstance(_image, Unset):
            image = UNSET
        else:
            image = ImageEdits.from_dict(_image)

        _video = d.pop("video", UNSET)
        video: VideoEdits | Unset
        if isinstance(_video, Unset):
            video = UNSET
        else:
            video = VideoEdits.from_dict(_video)

        content_edits = cls(
            schema=schema,
            image=image,
            video=video,
        )

        return content_edits
