from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.moviik_branch import MoviikBranch


T = TypeVar("T", bound="ListMoviikBranchesOutputBody")


@_attrs_define
class ListMoviikBranchesOutputBody:
    """
    Attributes:
        branches (list[MoviikBranch] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    branches: list[MoviikBranch] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        branches: list[dict[str, Any]] | None
        if isinstance(self.branches, list):
            branches = []
            for branches_type_0_item_data in self.branches:
                branches_type_0_item = branches_type_0_item_data.to_dict()
                branches.append(branches_type_0_item)

        else:
            branches = self.branches

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "branches": branches,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.moviik_branch import MoviikBranch  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_branches(data: object) -> list[MoviikBranch] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                branches_type_0 = []
                _branches_type_0 = data
                for branches_type_0_item_data in _branches_type_0:
                    branches_type_0_item = MoviikBranch.from_dict(branches_type_0_item_data)

                    branches_type_0.append(branches_type_0_item)

                return branches_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[MoviikBranch] | None, data)

        branches = _parse_branches(d.pop("branches"))

        schema = d.pop("$schema", UNSET)

        list_moviik_branches_output_body = cls(
            branches=branches,
            schema=schema,
        )

        return list_moviik_branches_output_body
