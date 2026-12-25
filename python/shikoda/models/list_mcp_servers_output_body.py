from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.mcp_server import MCPServer


T = TypeVar("T", bound="ListMCPServersOutputBody")


@_attrs_define
class ListMCPServersOutputBody:
    """
    Attributes:
        available (bool): This Shikoda can use outside servers
        enabled (bool): The mcp-servers integration is on
        servers (list[MCPServer] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    available: bool
    enabled: bool
    servers: list[MCPServer] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        available = self.available

        enabled = self.enabled

        servers: list[dict[str, Any]] | None
        if isinstance(self.servers, list):
            servers = []
            for servers_type_0_item_data in self.servers:
                servers_type_0_item = servers_type_0_item_data.to_dict()
                servers.append(servers_type_0_item)

        else:
            servers = self.servers

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "available": available,
                "enabled": enabled,
                "servers": servers,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.mcp_server import MCPServer  # noqa: PLC0415

        d = dict(src_dict)
        available = d.pop("available")

        enabled = d.pop("enabled")

        def _parse_servers(data: object) -> list[MCPServer] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                servers_type_0 = []
                _servers_type_0 = data
                for servers_type_0_item_data in _servers_type_0:
                    servers_type_0_item = MCPServer.from_dict(servers_type_0_item_data)

                    servers_type_0.append(servers_type_0_item)

                return servers_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[MCPServer] | None, data)

        servers = _parse_servers(d.pop("servers"))

        schema = d.pop("$schema", UNSET)

        list_mcp_servers_output_body = cls(
            available=available,
            enabled=enabled,
            servers=servers,
            schema=schema,
        )

        return list_mcp_servers_output_body
