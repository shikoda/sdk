from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.deployment_content_kind import DeploymentContentKind

T = TypeVar("T", bound="DeploymentContent")


@_attrs_define
class DeploymentContent:
    """
    Attributes:
        id (UUID):
        kind (DeploymentContentKind):
        name (str):
        version (int):
    """

    id: UUID
    kind: DeploymentContentKind
    name: str
    version: int

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        kind = self.kind.value

        name = self.name

        version = self.version

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "kind": kind,
                "name": name,
                "version": version,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        kind = DeploymentContentKind(d.pop("kind"))

        name = d.pop("name")

        version = d.pop("version")

        deployment_content = cls(
            id=id,
            kind=kind,
            name=name,
            version=version,
        )

        return deployment_content
