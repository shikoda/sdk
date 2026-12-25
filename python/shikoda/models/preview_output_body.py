from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="PreviewOutputBody")


@_attrs_define
class PreviewOutputBody:
    """
    Attributes:
        expires_at (datetime.datetime):
        token (str): For the web player: open it with #preview=<token>
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    expires_at: datetime.datetime
    token: str
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        expires_at = self.expires_at.isoformat()

        token = self.token

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "expires_at": expires_at,
                "token": token,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))

        token = d.pop("token")

        schema = d.pop("$schema", UNSET)

        preview_output_body = cls(
            expires_at=expires_at,
            token=token,
            schema=schema,
        )

        return preview_output_body
