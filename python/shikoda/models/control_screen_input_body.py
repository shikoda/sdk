from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.control_screen_input_body_action import ControlScreenInputBodyAction
from ..types import UNSET, Unset

T = TypeVar("T", bound="ControlScreenInputBody")


@_attrs_define
class ControlScreenInputBody:
    """
    Attributes:
        action (ControlScreenInputBodyAction):
        schema (str | Unset): A URL to the JSON Schema for this object.
        check (str | Unset): fix: the device check to fix, one of host.checks the player fixes by itself (fix remote)
            and that needs attention
        level (int | Unset): set_volume and set_brightness: 0 to 100
    """

    action: ControlScreenInputBodyAction
    schema: str | Unset = UNSET
    check: str | Unset = UNSET
    level: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        action = self.action.value

        schema = self.schema

        check = self.check

        level = self.level

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "action": action,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if check is not UNSET:
            field_dict["check"] = check
        if level is not UNSET:
            field_dict["level"] = level

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        action = ControlScreenInputBodyAction(d.pop("action"))

        schema = d.pop("$schema", UNSET)

        check = d.pop("check", UNSET)

        level = d.pop("level", UNSET)

        control_screen_input_body = cls(
            action=action,
            schema=schema,
            check=check,
            level=level,
        )

        return control_screen_input_body
