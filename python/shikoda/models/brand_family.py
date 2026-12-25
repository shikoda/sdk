from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.brand_font_face import BrandFontFace


T = TypeVar("T", bound="BrandFamily")


@_attrs_define
class BrandFamily:
    """
    Attributes:
        faces (list[BrandFontFace] | None):
        family (str): As a text layer names it (family)
    """

    faces: list[BrandFontFace] | None
    family: str

    def to_dict(self) -> dict[str, Any]:
        faces: list[dict[str, Any]] | None
        if isinstance(self.faces, list):
            faces = []
            for faces_type_0_item_data in self.faces:
                faces_type_0_item = faces_type_0_item_data.to_dict()
                faces.append(faces_type_0_item)

        else:
            faces = self.faces

        family = self.family

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "faces": faces,
                "family": family,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.brand_font_face import BrandFontFace  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_faces(data: object) -> list[BrandFontFace] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                faces_type_0 = []
                _faces_type_0 = data
                for faces_type_0_item_data in _faces_type_0:
                    faces_type_0_item = BrandFontFace.from_dict(faces_type_0_item_data)

                    faces_type_0.append(faces_type_0_item)

                return faces_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[BrandFontFace] | None, data)

        faces = _parse_faces(d.pop("faces"))

        family = d.pop("family")

        brand_family = cls(
            faces=faces,
            family=family,
        )

        return brand_family
