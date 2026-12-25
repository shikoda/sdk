from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.hub import Hub


T = TypeVar("T", bound="ListHubsOutputBody")


@_attrs_define
class ListHubsOutputBody:
    """
    Attributes:
        hubs (list[Hub] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    hubs: list[Hub] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        hubs: list[dict[str, Any]] | None
        if isinstance(self.hubs, list):
            hubs = []
            for hubs_type_0_item_data in self.hubs:
                hubs_type_0_item = hubs_type_0_item_data.to_dict()
                hubs.append(hubs_type_0_item)

        else:
            hubs = self.hubs

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "hubs": hubs,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.hub import Hub  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_hubs(data: object) -> list[Hub] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                hubs_type_0 = []
                _hubs_type_0 = data
                for hubs_type_0_item_data in _hubs_type_0:
                    hubs_type_0_item = Hub.from_dict(hubs_type_0_item_data)

                    hubs_type_0.append(hubs_type_0_item)

                return hubs_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[Hub] | None, data)

        hubs = _parse_hubs(d.pop("hubs"))

        schema = d.pop("$schema", UNSET)

        list_hubs_output_body = cls(
            hubs=hubs,
            schema=schema,
        )

        return list_hubs_output_body
