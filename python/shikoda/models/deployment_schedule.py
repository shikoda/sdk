from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

T = TypeVar("T", bound="DeploymentSchedule")


@_attrs_define
class DeploymentSchedule:
    """
    Attributes:
        id (UUID):
        name (str): The version's name
        version (int):
    """

    id: UUID
    name: str
    version: int

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        name = self.name

        version = self.version

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "name": name,
                "version": version,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        name = d.pop("name")

        version = d.pop("version")

        deployment_schedule = cls(
            id=id,
            name=name,
            version=version,
        )

        return deployment_schedule
