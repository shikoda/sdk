from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="AddSSODomainInputBody")


@_attrs_define
class AddSSODomainInputBody:
    """
    Attributes:
        domain (str):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    domain: str
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        domain = self.domain

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "domain": domain,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        domain = d.pop("domain")

        schema = d.pop("$schema", UNSET)

        add_sso_domain_input_body = cls(
            domain=domain,
            schema=schema,
        )

        return add_sso_domain_input_body
