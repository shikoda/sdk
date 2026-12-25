from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.voice import Voice


T = TypeVar("T", bound="VoicesOutputBody")


@_attrs_define
class VoicesOutputBody:
    """
    Attributes:
        voices (list[Voice] | None): By language, then name
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    voices: list[Voice] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        voices: list[dict[str, Any]] | None
        if isinstance(self.voices, list):
            voices = []
            for voices_type_0_item_data in self.voices:
                voices_type_0_item = voices_type_0_item_data.to_dict()
                voices.append(voices_type_0_item)

        else:
            voices = self.voices

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "voices": voices,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.voice import Voice  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_voices(data: object) -> list[Voice] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                voices_type_0 = []
                _voices_type_0 = data
                for voices_type_0_item_data in _voices_type_0:
                    voices_type_0_item = Voice.from_dict(voices_type_0_item_data)

                    voices_type_0.append(voices_type_0_item)

                return voices_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[Voice] | None, data)

        voices = _parse_voices(d.pop("voices"))

        schema = d.pop("$schema", UNSET)

        voices_output_body = cls(
            voices=voices,
            schema=schema,
        )

        return voices_output_body
