from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.screen import Screen


T = TypeVar("T", bound="ListScreensOutputBody")


@_attrs_define
class ListScreensOutputBody:
    """
    Attributes:
        screens (list[Screen] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    screens: list[Screen] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        screens: list[dict[str, Any]] | None
        if isinstance(self.screens, list):
            screens = []
            for screens_type_0_item_data in self.screens:
                screens_type_0_item = screens_type_0_item_data.to_dict()
                screens.append(screens_type_0_item)

        else:
            screens = self.screens

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "screens": screens,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.screen import Screen  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_screens(data: object) -> list[Screen] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                screens_type_0 = []
                _screens_type_0 = data
                for screens_type_0_item_data in _screens_type_0:
                    screens_type_0_item = Screen.from_dict(screens_type_0_item_data)

                    screens_type_0.append(screens_type_0_item)

                return screens_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[Screen] | None, data)

        screens = _parse_screens(d.pop("screens"))

        schema = d.pop("$schema", UNSET)

        list_screens_output_body = cls(
            screens=screens,
            schema=schema,
        )

        return list_screens_output_body
