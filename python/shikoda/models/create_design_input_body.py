from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.create_design_input_body_kind import CreateDesignInputBodyKind
from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateDesignInputBody")


@_attrs_define
class CreateDesignInputBody:
    """
    Attributes:
        name (str):
        schema (str | Unset): A URL to the JSON Schema for this object.
        document (Any | Unset): The design (player schema/design.schema.json): {version: 1, width, height, background?,
            adapt?, music?: {sound: {contentId} or collection: a collection's id, volume?}, elements: [...]}; a component's
            artboard is the component. A widget: {version: 1, html, width?, height?, settings?: [{key, label?, type:
            text|number|color|boolean|select, default?, options?}], sources?}. Optional with template
        kind (CreateDesignInputBodyKind | Unset): design (default); component: a reusable piece other designs place as
            instances; widget: a small web page designs place in widget layers
        kit (str | Unset): The theme to link it to (list-brand-kits), in place of the document's kit; a template linked
            to a theme keeps its own. People without brand.manage must give one for a new design when the organization has
            kits
        template (str | Unset): A design to start from (kind design): one of Shikoda's templates by name (list-design-
            templates), or the id of one of the organization's designs marked as a template. Its document is copied; a
            document sent too is used instead
    """

    name: str
    schema: str | Unset = UNSET
    document: Any | Unset = UNSET
    kind: CreateDesignInputBodyKind | Unset = UNSET
    kit: str | Unset = UNSET
    template: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        schema = self.schema

        document = self.document

        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind.value

        kit = self.kit

        template = self.template

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if document is not UNSET:
            field_dict["document"] = document
        if kind is not UNSET:
            field_dict["kind"] = kind
        if kit is not UNSET:
            field_dict["kit"] = kit
        if template is not UNSET:
            field_dict["template"] = template

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        schema = d.pop("$schema", UNSET)

        document = d.pop("document", UNSET)

        _kind = d.pop("kind", UNSET)
        kind: CreateDesignInputBodyKind | Unset
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = CreateDesignInputBodyKind(_kind)

        kit = d.pop("kit", UNSET)

        template = d.pop("template", UNSET)

        create_design_input_body = cls(
            name=name,
            schema=schema,
            document=document,
            kind=kind,
            kit=kit,
            template=template,
        )

        return create_design_input_body
