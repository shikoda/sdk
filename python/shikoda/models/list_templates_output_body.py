from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.design_template import DesignTemplate
    from ..models.list_templates_output_body_pictures import ListTemplatesOutputBodyPictures


T = TypeVar("T", bound="ListTemplatesOutputBody")


@_attrs_define
class ListTemplatesOutputBody:
    """
    Attributes:
        pictures (ListTemplatesOutputBodyPictures): Each of Shikoda's pictures' address, by its id (shikoda/<name>)
        templates (list[DesignTemplate] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    pictures: ListTemplatesOutputBodyPictures
    templates: list[DesignTemplate] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        pictures = self.pictures.to_dict()

        templates: list[dict[str, Any]] | None
        if isinstance(self.templates, list):
            templates = []
            for templates_type_0_item_data in self.templates:
                templates_type_0_item = templates_type_0_item_data.to_dict()
                templates.append(templates_type_0_item)

        else:
            templates = self.templates

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "pictures": pictures,
                "templates": templates,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.design_template import DesignTemplate  # noqa: PLC0415
        from ..models.list_templates_output_body_pictures import ListTemplatesOutputBodyPictures  # noqa: PLC0415

        d = dict(src_dict)
        pictures = ListTemplatesOutputBodyPictures.from_dict(d.pop("pictures"))

        def _parse_templates(data: object) -> list[DesignTemplate] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                templates_type_0 = []
                _templates_type_0 = data
                for templates_type_0_item_data in _templates_type_0:
                    templates_type_0_item = DesignTemplate.from_dict(templates_type_0_item_data)

                    templates_type_0.append(templates_type_0_item)

                return templates_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[DesignTemplate] | None, data)

        templates = _parse_templates(d.pop("templates"))

        schema = d.pop("$schema", UNSET)

        list_templates_output_body = cls(
            pictures=pictures,
            templates=templates,
            schema=schema,
        )

        return list_templates_output_body
