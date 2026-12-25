from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.voice_gender import VoiceGender

T = TypeVar("T", bound="Voice")


@_attrs_define
class Voice:
    """
    Attributes:
        gender (VoiceGender):
        id (str): What a speak step names, e.g. Ines
        language (str): e.g. pt-PT
        language_name (str): In English, e.g. Portuguese (Portugal)
        name (str): e.g. Inês
    """

    gender: VoiceGender
    id: str
    language: str
    language_name: str
    name: str

    def to_dict(self) -> dict[str, Any]:
        gender = self.gender.value

        id = self.id

        language = self.language

        language_name = self.language_name

        name = self.name

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "gender": gender,
                "id": id,
                "language": language,
                "language_name": language_name,
                "name": name,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        gender = VoiceGender(d.pop("gender"))

        id = d.pop("id")

        language = d.pop("language")

        language_name = d.pop("language_name")

        name = d.pop("name")

        voice = cls(
            gender=gender,
            id=id,
            language=language,
            language_name=language_name,
            name=name,
        )

        return voice
