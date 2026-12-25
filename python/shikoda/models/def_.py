from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.def_scope import DefScope

T = TypeVar("T", bound="Def")


@_attrs_define
class Def:
    """
    Attributes:
        description (str):
        group (str): For grouping in lists: Organization, People, Content, Fleet
        key (str):
        name (str):
        scope (DefScope): location: a grant limited to locations gives it only there; organization: everywhere
    """

    description: str
    group: str
    key: str
    name: str
    scope: DefScope

    def to_dict(self) -> dict[str, Any]:
        description = self.description

        group = self.group

        key = self.key

        name = self.name

        scope = self.scope.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "description": description,
                "group": group,
                "key": key,
                "name": name,
                "scope": scope,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        description = d.pop("description")

        group = d.pop("group")

        key = d.pop("key")

        name = d.pop("name")

        scope = DefScope(d.pop("scope"))

        def_ = cls(
            description=description,
            group=group,
            key=key,
            name=name,
            scope=scope,
        )

        return def_
