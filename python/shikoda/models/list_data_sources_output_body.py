from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.data_source import DataSource


T = TypeVar("T", bound="ListDataSourcesOutputBody")


@_attrs_define
class ListDataSourcesOutputBody:
    """
    Attributes:
        data_sources (list[DataSource] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    data_sources: list[DataSource] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        data_sources: list[dict[str, Any]] | None
        if isinstance(self.data_sources, list):
            data_sources = []
            for data_sources_type_0_item_data in self.data_sources:
                data_sources_type_0_item = data_sources_type_0_item_data.to_dict()
                data_sources.append(data_sources_type_0_item)

        else:
            data_sources = self.data_sources

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "data_sources": data_sources,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.data_source import DataSource  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_data_sources(data: object) -> list[DataSource] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                data_sources_type_0 = []
                _data_sources_type_0 = data
                for data_sources_type_0_item_data in _data_sources_type_0:
                    data_sources_type_0_item = DataSource.from_dict(data_sources_type_0_item_data)

                    data_sources_type_0.append(data_sources_type_0_item)

                return data_sources_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[DataSource] | None, data)

        data_sources = _parse_data_sources(d.pop("data_sources"))

        schema = d.pop("$schema", UNSET)

        list_data_sources_output_body = cls(
            data_sources=data_sources,
            schema=schema,
        )

        return list_data_sources_output_body
