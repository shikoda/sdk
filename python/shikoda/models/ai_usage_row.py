from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.ai_usage_row_kind import AIUsageRowKind

T = TypeVar("T", bound="AIUsageRow")


@_attrs_define
class AIUsageRow:
    """
    Attributes:
        calls (int):
        input_tokens (int):
        key (str): user, organization: its id (empty: nobody known); day: YYYY-MM-DD; total: empty
        kind (AIUsageRowKind):
        output_tokens (int):
    """

    calls: int
    input_tokens: int
    key: str
    kind: AIUsageRowKind
    output_tokens: int

    def to_dict(self) -> dict[str, Any]:
        calls = self.calls

        input_tokens = self.input_tokens

        key = self.key

        kind = self.kind.value

        output_tokens = self.output_tokens

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "calls": calls,
                "input_tokens": input_tokens,
                "key": key,
                "kind": kind,
                "output_tokens": output_tokens,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        calls = d.pop("calls")

        input_tokens = d.pop("input_tokens")

        key = d.pop("key")

        kind = AIUsageRowKind(d.pop("kind"))

        output_tokens = d.pop("output_tokens")

        ai_usage_row = cls(
            calls=calls,
            input_tokens=input_tokens,
            key=key,
            kind=kind,
            output_tokens=output_tokens,
        )

        return ai_usage_row
