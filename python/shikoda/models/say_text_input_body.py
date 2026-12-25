from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="SayTextInputBody")


@_attrs_define
class SayTextInputBody:
    """
    Attributes:
        text (str): What to say, its values filled in
        voice (str): A voice's id (list-voices)
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    text: str
    voice: str
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        text = self.text

        voice = self.voice

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "text": text,
                "voice": voice,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        text = d.pop("text")

        voice = d.pop("voice")

        schema = d.pop("$schema", UNSET)

        say_text_input_body = cls(
            text=text,
            voice=voice,
            schema=schema,
        )

        return say_text_input_body
