from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.brand_family import BrandFamily
    from ..models.brand_kit import BrandKit


T = TypeVar("T", bound="ListBrandKitsOutputBody")


@_attrs_define
class ListBrandKitsOutputBody:
    """
    Attributes:
        families (list[BrandFamily] | None): The organization's own fonts, by family, ready ones only
        kits (list[BrandKit] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    families: list[BrandFamily] | None
    kits: list[BrandKit] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        families: list[dict[str, Any]] | None
        if isinstance(self.families, list):
            families = []
            for families_type_0_item_data in self.families:
                families_type_0_item = families_type_0_item_data.to_dict()
                families.append(families_type_0_item)

        else:
            families = self.families

        kits: list[dict[str, Any]] | None
        if isinstance(self.kits, list):
            kits = []
            for kits_type_0_item_data in self.kits:
                kits_type_0_item = kits_type_0_item_data.to_dict()
                kits.append(kits_type_0_item)

        else:
            kits = self.kits

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "families": families,
                "kits": kits,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.brand_family import BrandFamily  # noqa: PLC0415
        from ..models.brand_kit import BrandKit  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_families(data: object) -> list[BrandFamily] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                families_type_0 = []
                _families_type_0 = data
                for families_type_0_item_data in _families_type_0:
                    families_type_0_item = BrandFamily.from_dict(families_type_0_item_data)

                    families_type_0.append(families_type_0_item)

                return families_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[BrandFamily] | None, data)

        families = _parse_families(d.pop("families"))

        def _parse_kits(data: object) -> list[BrandKit] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                kits_type_0 = []
                _kits_type_0 = data
                for kits_type_0_item_data in _kits_type_0:
                    kits_type_0_item = BrandKit.from_dict(kits_type_0_item_data)

                    kits_type_0.append(kits_type_0_item)

                return kits_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[BrandKit] | None, data)

        kits = _parse_kits(d.pop("kits"))

        schema = d.pop("$schema", UNSET)

        list_brand_kits_output_body = cls(
            families=families,
            kits=kits,
            schema=schema,
        )

        return list_brand_kits_output_body
