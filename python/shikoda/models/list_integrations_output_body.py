from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.integration import Integration


T = TypeVar("T", bound="ListIntegrationsOutputBody")


@_attrs_define
class ListIntegrationsOutputBody:
    """
    Attributes:
        integrations (list[Integration] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    integrations: list[Integration] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        integrations: list[dict[str, Any]] | None
        if isinstance(self.integrations, list):
            integrations = []
            for integrations_type_0_item_data in self.integrations:
                integrations_type_0_item = integrations_type_0_item_data.to_dict()
                integrations.append(integrations_type_0_item)

        else:
            integrations = self.integrations

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "integrations": integrations,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.integration import Integration  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_integrations(data: object) -> list[Integration] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                integrations_type_0 = []
                _integrations_type_0 = data
                for integrations_type_0_item_data in _integrations_type_0:
                    integrations_type_0_item = Integration.from_dict(integrations_type_0_item_data)

                    integrations_type_0.append(integrations_type_0_item)

                return integrations_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[Integration] | None, data)

        integrations = _parse_integrations(d.pop("integrations"))

        schema = d.pop("$schema", UNSET)

        list_integrations_output_body = cls(
            integrations=integrations,
            schema=schema,
        )

        return list_integrations_output_body
