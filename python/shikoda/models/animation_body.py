from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="AnimationBody")


@_attrs_define
class AnimationBody:
    """
    Attributes:
        schema (str | Unset): A URL to the JSON Schema for this object.
        document (Any | Unset): The design schema's $defs/animation: {version: 1, targets?: [{id, name}] (layers a
            design picks; self is the layer that played it), nodes: [{id, step: {kind: blink|pulse|shake|bounce|flash|fade-
            in|slide-in|zoom-in|fade-out|slide-out|zoom-out|wait|sound, durationMs?, repeat?, scale?, distance?, from?, to?,
            color?, sound?: {contentId}}, target?}], edges: [{from: start or a step's id, to}]}
        name (str | Unset):
    """

    schema: str | Unset = UNSET
    document: Any | Unset = UNSET
    name: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        schema = self.schema

        document = self.document

        name = self.name

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if document is not UNSET:
            field_dict["document"] = document
        if name is not UNSET:
            field_dict["name"] = name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        schema = d.pop("$schema", UNSET)

        document = d.pop("document", UNSET)

        name = d.pop("name", UNSET)

        animation_body = cls(
            schema=schema,
            document=document,
            name=name,
        )

        return animation_body
