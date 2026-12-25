from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.audit_entry import AuditEntry


T = TypeVar("T", bound="ListAuditOutputBody")


@_attrs_define
class ListAuditOutputBody:
    """
    Attributes:
        entries (list[AuditEntry] | None):
        limit (int):
        page (int):
        pages (int):
        total (int): Entries matching, on every page
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    entries: list[AuditEntry] | None
    limit: int
    page: int
    pages: int
    total: int
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        entries: list[dict[str, Any]] | None
        if isinstance(self.entries, list):
            entries = []
            for entries_type_0_item_data in self.entries:
                entries_type_0_item = entries_type_0_item_data.to_dict()
                entries.append(entries_type_0_item)

        else:
            entries = self.entries

        limit = self.limit

        page = self.page

        pages = self.pages

        total = self.total

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "entries": entries,
                "limit": limit,
                "page": page,
                "pages": pages,
                "total": total,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.audit_entry import AuditEntry  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_entries(data: object) -> list[AuditEntry] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                entries_type_0 = []
                _entries_type_0 = data
                for entries_type_0_item_data in _entries_type_0:
                    entries_type_0_item = AuditEntry.from_dict(entries_type_0_item_data)

                    entries_type_0.append(entries_type_0_item)

                return entries_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[AuditEntry] | None, data)

        entries = _parse_entries(d.pop("entries"))

        limit = d.pop("limit")

        page = d.pop("page")

        pages = d.pop("pages")

        total = d.pop("total")

        schema = d.pop("$schema", UNSET)

        list_audit_output_body = cls(
            entries=entries,
            limit=limit,
            page=page,
            pages=pages,
            total=total,
            schema=schema,
        )

        return list_audit_output_body
