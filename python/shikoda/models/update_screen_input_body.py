from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..models.update_screen_input_body_rotation import UpdateScreenInputBodyRotation
from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateScreenInputBody")


@_attrs_define
class UpdateScreenInputBody:
    """
    Attributes:
        schema (str | Unset): A URL to the JSON Schema for this object.
        audience_per_hour (int | Unset): About how many people can see it in an hour while open; 0 clears it
        hub_id (str | Unset): The hub its player goes through (it mirrors what the screen plays); "" for none
        location_id (UUID | Unset): Move it to another of the organization's locations
        name (str | Unset):
        rotation (UpdateScreenInputBodyRotation | Unset): Turn the picture clockwise by this many degrees, for a display
            mounted on its side (90 or 270) or upside down (180)
        size_inches (float | Unset): The display's diagonal in inches (at least 1); 0 clears it
        tags (list[str] | Unset): All its tags (replacing them); graph playlists' screen_tag conditions match them
    """

    schema: str | Unset = UNSET
    audience_per_hour: int | Unset = UNSET
    hub_id: str | Unset = UNSET
    location_id: UUID | Unset = UNSET
    name: str | Unset = UNSET
    rotation: UpdateScreenInputBodyRotation | Unset = UNSET
    size_inches: float | Unset = UNSET
    tags: list[str] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        schema = self.schema

        audience_per_hour = self.audience_per_hour

        hub_id = self.hub_id

        location_id: str | Unset = UNSET
        if not isinstance(self.location_id, Unset):
            location_id = str(self.location_id)

        name = self.name

        rotation: int | Unset = UNSET
        if not isinstance(self.rotation, Unset):
            rotation = self.rotation.value

        size_inches = self.size_inches

        tags: list[str] | Unset = UNSET
        if not isinstance(self.tags, Unset):
            tags = self.tags

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if audience_per_hour is not UNSET:
            field_dict["audience_per_hour"] = audience_per_hour
        if hub_id is not UNSET:
            field_dict["hub_id"] = hub_id
        if location_id is not UNSET:
            field_dict["location_id"] = location_id
        if name is not UNSET:
            field_dict["name"] = name
        if rotation is not UNSET:
            field_dict["rotation"] = rotation
        if size_inches is not UNSET:
            field_dict["size_inches"] = size_inches
        if tags is not UNSET:
            field_dict["tags"] = tags

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        schema = d.pop("$schema", UNSET)

        audience_per_hour = d.pop("audience_per_hour", UNSET)

        hub_id = d.pop("hub_id", UNSET)

        _location_id = d.pop("location_id", UNSET)
        location_id: UUID | Unset
        if isinstance(_location_id, Unset):
            location_id = UNSET
        else:
            location_id = UUID(_location_id)

        name = d.pop("name", UNSET)

        _rotation = d.pop("rotation", UNSET)
        rotation: UpdateScreenInputBodyRotation | Unset
        if isinstance(_rotation, Unset):
            rotation = UNSET
        else:
            rotation = UpdateScreenInputBodyRotation(_rotation)

        size_inches = d.pop("size_inches", UNSET)

        tags = cast(list[str], d.pop("tags", UNSET))

        update_screen_input_body = cls(
            schema=schema,
            audience_per_hour=audience_per_hour,
            hub_id=hub_id,
            location_id=location_id,
            name=name,
            rotation=rotation,
            size_inches=size_inches,
            tags=tags,
        )

        return update_screen_input_body
