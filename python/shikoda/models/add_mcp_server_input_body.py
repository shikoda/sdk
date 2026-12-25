from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="AddMCPServerInputBody")


@_attrs_define
class AddMCPServerInputBody:
    """
    Attributes:
        name (str):
        url (str): The MCP endpoint (streamable HTTP)
        schema (str | Unset): A URL to the JSON Schema for this object.
        client_id (str | Unset): Only for servers without dynamic client registration: Shikoda's client id there
            (redirect URI: <API>/v1/mcp/callback)
        client_secret (str | Unset):
    """

    name: str
    url: str
    schema: str | Unset = UNSET
    client_id: str | Unset = UNSET
    client_secret: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        url = self.url

        schema = self.schema

        client_id = self.client_id

        client_secret = self.client_secret

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "url": url,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if client_id is not UNSET:
            field_dict["client_id"] = client_id
        if client_secret is not UNSET:
            field_dict["client_secret"] = client_secret

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        url = d.pop("url")

        schema = d.pop("$schema", UNSET)

        client_id = d.pop("client_id", UNSET)

        client_secret = d.pop("client_secret", UNSET)

        add_mcp_server_input_body = cls(
            name=name,
            url=url,
            schema=schema,
            client_id=client_id,
            client_secret=client_secret,
        )

        return add_mcp_server_input_body
