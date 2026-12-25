from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.condition_op import ConditionOp
from ..models.condition_type import ConditionType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.row_key import RowKey


T = TypeVar("T", bound="Condition")


@_attrs_define
class Condition:
    """
    Attributes:
        type_ (ConditionType):
        column (str | Unset): data: the column's key
        days (list[int] | None | Unset): weekday: 0 = Sunday
        end (str | Unset): time: HH:MM, excluded; before start wraps past midnight
        from_ (str | Unset): date: YYYY-MM-DD; datetime: YYYY-MM-DDTHH:MM
        ids (list[str] | None | Unset): location: location ids
        key (RowKey | Unset):
        not_ (bool | Unset): Holds when the condition doesn't
        op (ConditionOp | Unset): data: eq and ne compare numbers when both are, else words (case ignored); lt and gt
            numbers only; contains words. No value: doesn't hold
        row (int | Unset): data: by position, 0 (the default) the first; ignored with a key
        rule (str | Unset): rule: the rule's id; holds when all its conditions do. No not; not inside a rule
        source (str | Unset): data: the data source's id
        start (str | Unset): time: HH:MM
        tags (list[str] | None | Unset): screen_tag: the screen has any of these
        to (str | Unset): date: YYYY-MM-DD, included; datetime: YYYY-MM-DDTHH:MM, excluded
        value (str | Unset): data: what to compare with
    """

    type_: ConditionType
    column: str | Unset = UNSET
    days: list[int] | None | Unset = UNSET
    end: str | Unset = UNSET
    from_: str | Unset = UNSET
    ids: list[str] | None | Unset = UNSET
    key: RowKey | Unset = UNSET
    not_: bool | Unset = UNSET
    op: ConditionOp | Unset = UNSET
    row: int | Unset = UNSET
    rule: str | Unset = UNSET
    source: str | Unset = UNSET
    start: str | Unset = UNSET
    tags: list[str] | None | Unset = UNSET
    to: str | Unset = UNSET
    value: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_.value

        column = self.column

        days: list[int] | None | Unset
        if isinstance(self.days, Unset):
            days = UNSET
        elif isinstance(self.days, list):
            days = self.days

        else:
            days = self.days

        end = self.end

        from_ = self.from_

        ids: list[str] | None | Unset
        if isinstance(self.ids, Unset):
            ids = UNSET
        elif isinstance(self.ids, list):
            ids = self.ids

        else:
            ids = self.ids

        key: dict[str, Any] | Unset = UNSET
        if not isinstance(self.key, Unset):
            key = self.key.to_dict()

        not_ = self.not_

        op: str | Unset = UNSET
        if not isinstance(self.op, Unset):
            op = self.op.value

        row = self.row

        rule = self.rule

        source = self.source

        start = self.start

        tags: list[str] | None | Unset
        if isinstance(self.tags, Unset):
            tags = UNSET
        elif isinstance(self.tags, list):
            tags = self.tags

        else:
            tags = self.tags

        to = self.to

        value = self.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "type": type_,
            }
        )
        if column is not UNSET:
            field_dict["column"] = column
        if days is not UNSET:
            field_dict["days"] = days
        if end is not UNSET:
            field_dict["end"] = end
        if from_ is not UNSET:
            field_dict["from"] = from_
        if ids is not UNSET:
            field_dict["ids"] = ids
        if key is not UNSET:
            field_dict["key"] = key
        if not_ is not UNSET:
            field_dict["not"] = not_
        if op is not UNSET:
            field_dict["op"] = op
        if row is not UNSET:
            field_dict["row"] = row
        if rule is not UNSET:
            field_dict["rule"] = rule
        if source is not UNSET:
            field_dict["source"] = source
        if start is not UNSET:
            field_dict["start"] = start
        if tags is not UNSET:
            field_dict["tags"] = tags
        if to is not UNSET:
            field_dict["to"] = to
        if value is not UNSET:
            field_dict["value"] = value

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.row_key import RowKey  # noqa: PLC0415

        d = dict(src_dict)
        type_ = ConditionType(d.pop("type"))

        column = d.pop("column", UNSET)

        def _parse_days(data: object) -> list[int] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                days_type_0 = cast(list[int], data)

                return days_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int] | None | Unset, data)

        days = _parse_days(d.pop("days", UNSET))

        end = d.pop("end", UNSET)

        from_ = d.pop("from", UNSET)

        def _parse_ids(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                ids_type_0 = cast(list[str], data)

                return ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        ids = _parse_ids(d.pop("ids", UNSET))

        _key = d.pop("key", UNSET)
        key: RowKey | Unset
        if isinstance(_key, Unset):
            key = UNSET
        else:
            key = RowKey.from_dict(_key)

        not_ = d.pop("not", UNSET)

        _op = d.pop("op", UNSET)
        op: ConditionOp | Unset
        if isinstance(_op, Unset):
            op = UNSET
        else:
            op = ConditionOp(_op)

        row = d.pop("row", UNSET)

        rule = d.pop("rule", UNSET)

        source = d.pop("source", UNSET)

        start = d.pop("start", UNSET)

        def _parse_tags(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                tags_type_0 = cast(list[str], data)

                return tags_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        tags = _parse_tags(d.pop("tags", UNSET))

        to = d.pop("to", UNSET)

        value = d.pop("value", UNSET)

        condition = cls(
            type_=type_,
            column=column,
            days=days,
            end=end,
            from_=from_,
            ids=ids,
            key=key,
            not_=not_,
            op=op,
            row=row,
            rule=rule,
            source=source,
            start=start,
            tags=tags,
            to=to,
            value=value,
        )

        return condition
