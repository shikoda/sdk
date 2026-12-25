from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.api_key import APIKey


T = TypeVar("T", bound="ListAPIKeysOutputBody")


@_attrs_define
class ListAPIKeysOutputBody:
    """
    Attributes:
        keys (list[APIKey] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    keys: list[APIKey] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        keys: list[dict[str, Any]] | None
        if isinstance(self.keys, list):
            keys = []
            for keys_type_0_item_data in self.keys:
                keys_type_0_item = keys_type_0_item_data.to_dict()
                keys.append(keys_type_0_item)

        else:
            keys = self.keys

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "keys": keys,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.api_key import APIKey  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_keys(data: object) -> list[APIKey] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                keys_type_0 = []
                _keys_type_0 = data
                for keys_type_0_item_data in _keys_type_0:
                    keys_type_0_item = APIKey.from_dict(keys_type_0_item_data)

                    keys_type_0.append(keys_type_0_item)

                return keys_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[APIKey] | None, data)

        keys = _parse_keys(d.pop("keys"))

        schema = d.pop("$schema", UNSET)

        list_api_keys_output_body = cls(
            keys=keys,
            schema=schema,
        )

        return list_api_keys_output_body
