from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.deployment import Deployment


T = TypeVar("T", bound="ListDeploymentsOutputBody")


@_attrs_define
class ListDeploymentsOutputBody:
    """
    Attributes:
        deployments (list[Deployment] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    deployments: list[Deployment] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        deployments: list[dict[str, Any]] | None
        if isinstance(self.deployments, list):
            deployments = []
            for deployments_type_0_item_data in self.deployments:
                deployments_type_0_item = deployments_type_0_item_data.to_dict()
                deployments.append(deployments_type_0_item)

        else:
            deployments = self.deployments

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "deployments": deployments,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.deployment import Deployment  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_deployments(data: object) -> list[Deployment] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                deployments_type_0 = []
                _deployments_type_0 = data
                for deployments_type_0_item_data in _deployments_type_0:
                    deployments_type_0_item = Deployment.from_dict(deployments_type_0_item_data)

                    deployments_type_0.append(deployments_type_0_item)

                return deployments_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[Deployment] | None, data)

        deployments = _parse_deployments(d.pop("deployments"))

        schema = d.pop("$schema", UNSET)

        list_deployments_output_body = cls(
            deployments=deployments,
            schema=schema,
        )

        return list_deployments_output_body
