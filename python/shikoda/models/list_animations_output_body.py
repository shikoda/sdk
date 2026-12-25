from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.animation import Animation


T = TypeVar("T", bound="ListAnimationsOutputBody")


@_attrs_define
class ListAnimationsOutputBody:
    """
    Attributes:
        animations (list[Animation] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    animations: list[Animation] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        animations: list[dict[str, Any]] | None
        if isinstance(self.animations, list):
            animations = []
            for animations_type_0_item_data in self.animations:
                animations_type_0_item = animations_type_0_item_data.to_dict()
                animations.append(animations_type_0_item)

        else:
            animations = self.animations

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "animations": animations,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.animation import Animation  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_animations(data: object) -> list[Animation] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                animations_type_0 = []
                _animations_type_0 = data
                for animations_type_0_item_data in _animations_type_0:
                    animations_type_0_item = Animation.from_dict(animations_type_0_item_data)

                    animations_type_0.append(animations_type_0_item)

                return animations_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[Animation] | None, data)

        animations = _parse_animations(d.pop("animations"))

        schema = d.pop("$schema", UNSET)

        list_animations_output_body = cls(
            animations=animations,
            schema=schema,
        )

        return list_animations_output_body
