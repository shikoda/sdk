from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.screen_screenshot import ScreenScreenshot


T = TypeVar("T", bound="ListScreenshotsOutputBody")


@_attrs_define
class ListScreenshotsOutputBody:
    """
    Attributes:
        screenshots (list[ScreenScreenshot] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    screenshots: list[ScreenScreenshot] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        screenshots: list[dict[str, Any]] | None
        if isinstance(self.screenshots, list):
            screenshots = []
            for screenshots_type_0_item_data in self.screenshots:
                screenshots_type_0_item = screenshots_type_0_item_data.to_dict()
                screenshots.append(screenshots_type_0_item)

        else:
            screenshots = self.screenshots

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "screenshots": screenshots,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.screen_screenshot import ScreenScreenshot  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_screenshots(data: object) -> list[ScreenScreenshot] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                screenshots_type_0 = []
                _screenshots_type_0 = data
                for screenshots_type_0_item_data in _screenshots_type_0:
                    screenshots_type_0_item = ScreenScreenshot.from_dict(screenshots_type_0_item_data)

                    screenshots_type_0.append(screenshots_type_0_item)

                return screenshots_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ScreenScreenshot] | None, data)

        screenshots = _parse_screenshots(d.pop("screenshots"))

        schema = d.pop("$schema", UNSET)

        list_screenshots_output_body = cls(
            screenshots=screenshots,
            schema=schema,
        )

        return list_screenshots_output_body
