from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.facet import Facet


T = TypeVar("T", bound="ContentFiltersOutputBody")


@_attrs_define
class ContentFiltersOutputBody:
    """
    Attributes:
        added_by (list[Facet] | None): People who added content (key: user id)
        kinds (list[Facet] | None):
        sources (list[Facet] | None):
        statuses (list[Facet] | None):
        tags (list[Facet] | None): The 40 most used
        total (int): Items in the library
        usage (list[Facet] | None): In use (key yes) or not (no), for the used filter
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    added_by: list[Facet] | None
    kinds: list[Facet] | None
    sources: list[Facet] | None
    statuses: list[Facet] | None
    tags: list[Facet] | None
    total: int
    usage: list[Facet] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        added_by: list[dict[str, Any]] | None
        if isinstance(self.added_by, list):
            added_by = []
            for added_by_type_0_item_data in self.added_by:
                added_by_type_0_item = added_by_type_0_item_data.to_dict()
                added_by.append(added_by_type_0_item)

        else:
            added_by = self.added_by

        kinds: list[dict[str, Any]] | None
        if isinstance(self.kinds, list):
            kinds = []
            for kinds_type_0_item_data in self.kinds:
                kinds_type_0_item = kinds_type_0_item_data.to_dict()
                kinds.append(kinds_type_0_item)

        else:
            kinds = self.kinds

        sources: list[dict[str, Any]] | None
        if isinstance(self.sources, list):
            sources = []
            for sources_type_0_item_data in self.sources:
                sources_type_0_item = sources_type_0_item_data.to_dict()
                sources.append(sources_type_0_item)

        else:
            sources = self.sources

        statuses: list[dict[str, Any]] | None
        if isinstance(self.statuses, list):
            statuses = []
            for statuses_type_0_item_data in self.statuses:
                statuses_type_0_item = statuses_type_0_item_data.to_dict()
                statuses.append(statuses_type_0_item)

        else:
            statuses = self.statuses

        tags: list[dict[str, Any]] | None
        if isinstance(self.tags, list):
            tags = []
            for tags_type_0_item_data in self.tags:
                tags_type_0_item = tags_type_0_item_data.to_dict()
                tags.append(tags_type_0_item)

        else:
            tags = self.tags

        total = self.total

        usage: list[dict[str, Any]] | None
        if isinstance(self.usage, list):
            usage = []
            for usage_type_0_item_data in self.usage:
                usage_type_0_item = usage_type_0_item_data.to_dict()
                usage.append(usage_type_0_item)

        else:
            usage = self.usage

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "added_by": added_by,
                "kinds": kinds,
                "sources": sources,
                "statuses": statuses,
                "tags": tags,
                "total": total,
                "usage": usage,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.facet import Facet  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_added_by(data: object) -> list[Facet] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                added_by_type_0 = []
                _added_by_type_0 = data
                for added_by_type_0_item_data in _added_by_type_0:
                    added_by_type_0_item = Facet.from_dict(added_by_type_0_item_data)

                    added_by_type_0.append(added_by_type_0_item)

                return added_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[Facet] | None, data)

        added_by = _parse_added_by(d.pop("added_by"))

        def _parse_kinds(data: object) -> list[Facet] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                kinds_type_0 = []
                _kinds_type_0 = data
                for kinds_type_0_item_data in _kinds_type_0:
                    kinds_type_0_item = Facet.from_dict(kinds_type_0_item_data)

                    kinds_type_0.append(kinds_type_0_item)

                return kinds_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[Facet] | None, data)

        kinds = _parse_kinds(d.pop("kinds"))

        def _parse_sources(data: object) -> list[Facet] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                sources_type_0 = []
                _sources_type_0 = data
                for sources_type_0_item_data in _sources_type_0:
                    sources_type_0_item = Facet.from_dict(sources_type_0_item_data)

                    sources_type_0.append(sources_type_0_item)

                return sources_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[Facet] | None, data)

        sources = _parse_sources(d.pop("sources"))

        def _parse_statuses(data: object) -> list[Facet] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                statuses_type_0 = []
                _statuses_type_0 = data
                for statuses_type_0_item_data in _statuses_type_0:
                    statuses_type_0_item = Facet.from_dict(statuses_type_0_item_data)

                    statuses_type_0.append(statuses_type_0_item)

                return statuses_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[Facet] | None, data)

        statuses = _parse_statuses(d.pop("statuses"))

        def _parse_tags(data: object) -> list[Facet] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                tags_type_0 = []
                _tags_type_0 = data
                for tags_type_0_item_data in _tags_type_0:
                    tags_type_0_item = Facet.from_dict(tags_type_0_item_data)

                    tags_type_0.append(tags_type_0_item)

                return tags_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[Facet] | None, data)

        tags = _parse_tags(d.pop("tags"))

        total = d.pop("total")

        def _parse_usage(data: object) -> list[Facet] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                usage_type_0 = []
                _usage_type_0 = data
                for usage_type_0_item_data in _usage_type_0:
                    usage_type_0_item = Facet.from_dict(usage_type_0_item_data)

                    usage_type_0.append(usage_type_0_item)

                return usage_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[Facet] | None, data)

        usage = _parse_usage(d.pop("usage"))

        schema = d.pop("$schema", UNSET)

        content_filters_output_body = cls(
            added_by=added_by,
            kinds=kinds,
            sources=sources,
            statuses=statuses,
            tags=tags,
            total=total,
            usage=usage,
            schema=schema,
        )

        return content_filters_output_body
