from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.plan_row import PlanRow


T = TypeVar("T", bound="PlanningOutputBody")


@_attrs_define
class PlanningOutputBody:
    """
    Attributes:
        from_ (datetime.datetime):
        rows (list[PlanRow] | None):
        until (datetime.datetime):
        schema (str | Unset): A URL to the JSON Schema for this object.
        more (bool | Unset): There are more places than shown: narrow it down
    """

    from_: datetime.datetime
    rows: list[PlanRow] | None
    until: datetime.datetime
    schema: str | Unset = UNSET
    more: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from_ = self.from_.isoformat()

        rows: list[dict[str, Any]] | None
        if isinstance(self.rows, list):
            rows = []
            for rows_type_0_item_data in self.rows:
                rows_type_0_item = rows_type_0_item_data.to_dict()
                rows.append(rows_type_0_item)

        else:
            rows = self.rows

        until = self.until.isoformat()

        schema = self.schema

        more = self.more

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "from": from_,
                "rows": rows,
                "until": until,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if more is not UNSET:
            field_dict["more"] = more

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.plan_row import PlanRow  # noqa: PLC0415

        d = dict(src_dict)
        from_ = datetime.datetime.fromisoformat(d.pop("from"))

        def _parse_rows(data: object) -> list[PlanRow] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                rows_type_0 = []
                _rows_type_0 = data
                for rows_type_0_item_data in _rows_type_0:
                    rows_type_0_item = PlanRow.from_dict(rows_type_0_item_data)

                    rows_type_0.append(rows_type_0_item)

                return rows_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[PlanRow] | None, data)

        rows = _parse_rows(d.pop("rows"))

        until = datetime.datetime.fromisoformat(d.pop("until"))

        schema = d.pop("$schema", UNSET)

        more = d.pop("more", UNSET)

        planning_output_body = cls(
            from_=from_,
            rows=rows,
            until=until,
            schema=schema,
            more=more,
        )

        return planning_output_body
