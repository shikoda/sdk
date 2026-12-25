from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.design_template_category import DesignTemplateCategory
from ..models.design_template_industries_type_0_item import DesignTemplateIndustriesType0Item
from ..types import UNSET, Unset

T = TypeVar("T", bound="DesignTemplate")


@_attrs_define
class DesignTemplate:
    """
    Attributes:
        category (DesignTemplateCategory):
        description (str):
        document (Any): The design (the player's design schema)
        height (int):
        industries (list[DesignTemplateIndustriesType0Item] | None): Where it's likely used; empty for any business
        name (str): create-design's template
        title (str): In English; the app names it in the user's language
        width (int):
        thumbnail_url (str | Unset): A picture of it; missing until the worker has drawn it
    """

    category: DesignTemplateCategory
    description: str
    document: Any
    height: int
    industries: list[DesignTemplateIndustriesType0Item] | None
    name: str
    title: str
    width: int
    thumbnail_url: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        category = self.category.value

        description = self.description

        document = self.document

        height = self.height

        industries: list[str] | None
        if isinstance(self.industries, list):
            industries = []
            for industries_type_0_item_data in self.industries:
                industries_type_0_item = industries_type_0_item_data.value
                industries.append(industries_type_0_item)

        else:
            industries = self.industries

        name = self.name

        title = self.title

        width = self.width

        thumbnail_url = self.thumbnail_url

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "category": category,
                "description": description,
                "document": document,
                "height": height,
                "industries": industries,
                "name": name,
                "title": title,
                "width": width,
            }
        )
        if thumbnail_url is not UNSET:
            field_dict["thumbnail_url"] = thumbnail_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        category = DesignTemplateCategory(d.pop("category"))

        description = d.pop("description")

        document = d.pop("document")

        height = d.pop("height")

        def _parse_industries(data: object) -> list[DesignTemplateIndustriesType0Item] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                industries_type_0 = []
                _industries_type_0 = data
                for industries_type_0_item_data in _industries_type_0:
                    industries_type_0_item = DesignTemplateIndustriesType0Item(industries_type_0_item_data)

                    industries_type_0.append(industries_type_0_item)

                return industries_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[DesignTemplateIndustriesType0Item] | None, data)

        industries = _parse_industries(d.pop("industries"))

        name = d.pop("name")

        title = d.pop("title")

        width = d.pop("width")

        thumbnail_url = d.pop("thumbnail_url", UNSET)

        design_template = cls(
            category=category,
            description=description,
            document=document,
            height=height,
            industries=industries,
            name=name,
            title=title,
            width=width,
            thumbnail_url=thumbnail_url,
        )

        return design_template
