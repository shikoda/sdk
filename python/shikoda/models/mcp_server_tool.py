from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="MCPServerTool")


@_attrs_define
class MCPServerTool:
    """
    Attributes:
        allowed (bool): The assistant may use it
        name (str):
        read_only (bool): The server says it only reads
        description (str | Unset):
        title (str | Unset):
    """

    allowed: bool
    name: str
    read_only: bool
    description: str | Unset = UNSET
    title: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        allowed = self.allowed

        name = self.name

        read_only = self.read_only

        description = self.description

        title = self.title

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "allowed": allowed,
                "name": name,
                "read_only": read_only,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if title is not UNSET:
            field_dict["title"] = title

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        allowed = d.pop("allowed")

        name = d.pop("name")

        read_only = d.pop("read_only")

        description = d.pop("description", UNSET)

        title = d.pop("title", UNSET)

        mcp_server_tool = cls(
            allowed=allowed,
            name=name,
            read_only=read_only,
            description=description,
            title=title,
        )

        return mcp_server_tool
