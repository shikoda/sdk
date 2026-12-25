from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="SSODomainOut")


@_attrs_define
class SSODomainOut:
    """
    Attributes:
        domain (str):
        id (UUID):
        record_name (str):
        record_value (str):
        schema (str | Unset): A URL to the JSON Schema for this object.
        verified_at (datetime.datetime | Unset):
    """

    domain: str
    id: UUID
    record_name: str
    record_value: str
    schema: str | Unset = UNSET
    verified_at: datetime.datetime | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        domain = self.domain

        id = str(self.id)

        record_name = self.record_name

        record_value = self.record_value

        schema = self.schema

        verified_at: str | Unset = UNSET
        if not isinstance(self.verified_at, Unset):
            verified_at = self.verified_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "domain": domain,
                "id": id,
                "record_name": record_name,
                "record_value": record_value,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if verified_at is not UNSET:
            field_dict["verified_at"] = verified_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        domain = d.pop("domain")

        id = UUID(d.pop("id"))

        record_name = d.pop("record_name")

        record_value = d.pop("record_value")

        schema = d.pop("$schema", UNSET)

        _verified_at = d.pop("verified_at", UNSET)
        verified_at: datetime.datetime | Unset
        if isinstance(_verified_at, Unset):
            verified_at = UNSET
        else:
            verified_at = datetime.datetime.fromisoformat(_verified_at)

        sso_domain_out = cls(
            domain=domain,
            id=id,
            record_name=record_name,
            record_value=record_value,
            schema=schema,
            verified_at=verified_at,
        )

        return sso_domain_out
