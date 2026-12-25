from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateAPIKeyInputBody")


@_attrs_define
class CreateAPIKeyInputBody:
    """
    Attributes:
        name (str): What uses it, e.g. Inventory sync
        permissions (list[str] | None): What it may do (list-permissions); only ones you have everywhere
        schema (str | Unset): A URL to the JSON Schema for this object.
        expires_at (datetime.datetime | Unset): When it stops working; none: until revoked
        location_ids (list[str] | None | Unset): Where its location permissions hold; none: wherever you have them (a
            service key: everywhere)
        service (bool | Unset): A service key: it acts as its own account, not as you, and keeps working when you leave
    """

    name: str
    permissions: list[str] | None
    schema: str | Unset = UNSET
    expires_at: datetime.datetime | Unset = UNSET
    location_ids: list[str] | None | Unset = UNSET
    service: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        permissions: list[str] | None
        if isinstance(self.permissions, list):
            permissions = self.permissions

        else:
            permissions = self.permissions

        schema = self.schema

        expires_at: str | Unset = UNSET
        if not isinstance(self.expires_at, Unset):
            expires_at = self.expires_at.isoformat()

        location_ids: list[str] | None | Unset
        if isinstance(self.location_ids, Unset):
            location_ids = UNSET
        elif isinstance(self.location_ids, list):
            location_ids = self.location_ids

        else:
            location_ids = self.location_ids

        service = self.service

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "permissions": permissions,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if expires_at is not UNSET:
            field_dict["expires_at"] = expires_at
        if location_ids is not UNSET:
            field_dict["location_ids"] = location_ids
        if service is not UNSET:
            field_dict["service"] = service

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        def _parse_permissions(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                permissions_type_0 = cast(list[str], data)

                return permissions_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        permissions = _parse_permissions(d.pop("permissions"))

        schema = d.pop("$schema", UNSET)

        _expires_at = d.pop("expires_at", UNSET)
        expires_at: datetime.datetime | Unset
        if isinstance(_expires_at, Unset):
            expires_at = UNSET
        else:
            expires_at = datetime.datetime.fromisoformat(_expires_at)

        def _parse_location_ids(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                location_ids_type_0 = cast(list[str], data)

                return location_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        location_ids = _parse_location_ids(d.pop("location_ids", UNSET))

        service = d.pop("service", UNSET)

        create_api_key_input_body = cls(
            name=name,
            permissions=permissions,
            schema=schema,
            expires_at=expires_at,
            location_ids=location_ids,
            service=service,
        )

        return create_api_key_input_body
