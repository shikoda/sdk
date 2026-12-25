from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.mcp_server_tool import MCPServerTool
    from ..models.user import User


T = TypeVar("T", bound="MCPServer")


@_attrs_define
class MCPServer:
    """
    Attributes:
        connected (bool): You can use it: your account is connected, or it needs no sign-in
        created_at (datetime.datetime):
        host (str):
        id (UUID):
        name (str):
        sign_in (bool): People connect their own account to use it
        tools (list[MCPServerTool] | None):
        url (str):
        schema (str | Unset): A URL to the JSON Schema for this object.
        created_by (User | Unset):
    """

    connected: bool
    created_at: datetime.datetime
    host: str
    id: UUID
    name: str
    sign_in: bool
    tools: list[MCPServerTool] | None
    url: str
    schema: str | Unset = UNSET
    created_by: User | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        connected = self.connected

        created_at = self.created_at.isoformat()

        host = self.host

        id = str(self.id)

        name = self.name

        sign_in = self.sign_in

        tools: list[dict[str, Any]] | None
        if isinstance(self.tools, list):
            tools = []
            for tools_type_0_item_data in self.tools:
                tools_type_0_item = tools_type_0_item_data.to_dict()
                tools.append(tools_type_0_item)

        else:
            tools = self.tools

        url = self.url

        schema = self.schema

        created_by: dict[str, Any] | Unset = UNSET
        if not isinstance(self.created_by, Unset):
            created_by = self.created_by.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "connected": connected,
                "created_at": created_at,
                "host": host,
                "id": id,
                "name": name,
                "sign_in": sign_in,
                "tools": tools,
                "url": url,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if created_by is not UNSET:
            field_dict["created_by"] = created_by

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.mcp_server_tool import MCPServerTool  # noqa: PLC0415
        from ..models.user import User  # noqa: PLC0415

        d = dict(src_dict)
        connected = d.pop("connected")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        host = d.pop("host")

        id = UUID(d.pop("id"))

        name = d.pop("name")

        sign_in = d.pop("sign_in")

        def _parse_tools(data: object) -> list[MCPServerTool] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                tools_type_0 = []
                _tools_type_0 = data
                for tools_type_0_item_data in _tools_type_0:
                    tools_type_0_item = MCPServerTool.from_dict(tools_type_0_item_data)

                    tools_type_0.append(tools_type_0_item)

                return tools_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[MCPServerTool] | None, data)

        tools = _parse_tools(d.pop("tools"))

        url = d.pop("url")

        schema = d.pop("$schema", UNSET)

        _created_by = d.pop("created_by", UNSET)
        created_by: User | Unset
        if isinstance(_created_by, Unset):
            created_by = UNSET
        else:
            created_by = User.from_dict(_created_by)

        mcp_server = cls(
            connected=connected,
            created_at=created_at,
            host=host,
            id=id,
            name=name,
            sign_in=sign_in,
            tools=tools,
            url=url,
            schema=schema,
            created_by=created_by,
        )

        return mcp_server
