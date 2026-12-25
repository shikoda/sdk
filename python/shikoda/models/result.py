from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.result_state import ResultState
from ..types import UNSET, Unset

T = TypeVar("T", bound="Result")


@_attrs_define
class Result:
    """
    Attributes:
        at (datetime.datetime):
        screen_id (str):
        state (ResultState):
        schema (str | Unset): A URL to the JSON Schema for this object.
        error (str | Unset): Why it failed, as the player says: unsupported, or the device's reason
    """

    at: datetime.datetime
    screen_id: str
    state: ResultState
    schema: str | Unset = UNSET
    error: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        at = self.at.isoformat()

        screen_id = self.screen_id

        state = self.state.value

        schema = self.schema

        error = self.error

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "at": at,
                "screen_id": screen_id,
                "state": state,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if error is not UNSET:
            field_dict["error"] = error

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        at = datetime.datetime.fromisoformat(d.pop("at"))

        screen_id = d.pop("screen_id")

        state = ResultState(d.pop("state"))

        schema = d.pop("$schema", UNSET)

        error = d.pop("error", UNSET)

        result = cls(
            at=at,
            screen_id=screen_id,
            state=state,
            schema=schema,
            error=error,
        )

        return result
