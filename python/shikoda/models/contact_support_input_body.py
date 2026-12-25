from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="ContactSupportInputBody")


@_attrs_define
class ContactSupportInputBody:
    """
    Attributes:
        message (str): What happened, or the question
        schema (str | Unset): A URL to the JSON Schema for this object.
        client (str | Unset): The app's version and browser
        page (str | Unset): The app page it's about (its address)
    """

    message: str
    schema: str | Unset = UNSET
    client: str | Unset = UNSET
    page: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        message = self.message

        schema = self.schema

        client = self.client

        page = self.page

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "message": message,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if client is not UNSET:
            field_dict["client"] = client
        if page is not UNSET:
            field_dict["page"] = page

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        message = d.pop("message")

        schema = d.pop("$schema", UNSET)

        client = d.pop("client", UNSET)

        page = d.pop("page", UNSET)

        contact_support_input_body = cls(
            message=message,
            schema=schema,
            client=client,
            page=page,
        )

        return contact_support_input_body
