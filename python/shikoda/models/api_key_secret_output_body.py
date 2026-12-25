from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.author_ref import AuthorRef


T = TypeVar("T", bound="APIKeySecretOutputBody")


@_attrs_define
class APIKeySecretOutputBody:
    """
    Attributes:
        active (bool): False once expired, or when a personal key's maker is no longer in the organization
        created_at (datetime.datetime):
        created_by (AuthorRef):
        id (UUID):
        location_ids (list[str] | None): Where its location permissions hold; empty: wherever its maker has them (a
            service key: everywhere)
        name (str):
        permissions (list[str] | None):
        prefix (str): How its secret starts, to tell keys apart
        service (bool): A service key: it acts as its own account, not its maker
        token (str): The secret: send it as Authorization: Bearer <token>. Shown only now
        schema (str | Unset): A URL to the JSON Schema for this object.
        expires_at (datetime.datetime | Unset):
        last_used_at (datetime.datetime | Unset):
        last_used_ip (str | Unset):
    """

    active: bool
    created_at: datetime.datetime
    created_by: AuthorRef
    id: UUID
    location_ids: list[str] | None
    name: str
    permissions: list[str] | None
    prefix: str
    service: bool
    token: str
    schema: str | Unset = UNSET
    expires_at: datetime.datetime | Unset = UNSET
    last_used_at: datetime.datetime | Unset = UNSET
    last_used_ip: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        active = self.active

        created_at = self.created_at.isoformat()

        created_by = self.created_by.to_dict()

        id = str(self.id)

        location_ids: list[str] | None
        if isinstance(self.location_ids, list):
            location_ids = self.location_ids

        else:
            location_ids = self.location_ids

        name = self.name

        permissions: list[str] | None
        if isinstance(self.permissions, list):
            permissions = self.permissions

        else:
            permissions = self.permissions

        prefix = self.prefix

        service = self.service

        token = self.token

        schema = self.schema

        expires_at: str | Unset = UNSET
        if not isinstance(self.expires_at, Unset):
            expires_at = self.expires_at.isoformat()

        last_used_at: str | Unset = UNSET
        if not isinstance(self.last_used_at, Unset):
            last_used_at = self.last_used_at.isoformat()

        last_used_ip = self.last_used_ip

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "active": active,
                "created_at": created_at,
                "created_by": created_by,
                "id": id,
                "location_ids": location_ids,
                "name": name,
                "permissions": permissions,
                "prefix": prefix,
                "service": service,
                "token": token,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if expires_at is not UNSET:
            field_dict["expires_at"] = expires_at
        if last_used_at is not UNSET:
            field_dict["last_used_at"] = last_used_at
        if last_used_ip is not UNSET:
            field_dict["last_used_ip"] = last_used_ip

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.author_ref import AuthorRef  # noqa: PLC0415

        d = dict(src_dict)
        active = d.pop("active")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        created_by = AuthorRef.from_dict(d.pop("created_by"))

        id = UUID(d.pop("id"))

        def _parse_location_ids(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                location_ids_type_0 = cast(list[str], data)

                return location_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        location_ids = _parse_location_ids(d.pop("location_ids"))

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

        prefix = d.pop("prefix")

        service = d.pop("service")

        token = d.pop("token")

        schema = d.pop("$schema", UNSET)

        _expires_at = d.pop("expires_at", UNSET)
        expires_at: datetime.datetime | Unset
        if isinstance(_expires_at, Unset):
            expires_at = UNSET
        else:
            expires_at = datetime.datetime.fromisoformat(_expires_at)

        _last_used_at = d.pop("last_used_at", UNSET)
        last_used_at: datetime.datetime | Unset
        if isinstance(_last_used_at, Unset):
            last_used_at = UNSET
        else:
            last_used_at = datetime.datetime.fromisoformat(_last_used_at)

        last_used_ip = d.pop("last_used_ip", UNSET)

        api_key_secret_output_body = cls(
            active=active,
            created_at=created_at,
            created_by=created_by,
            id=id,
            location_ids=location_ids,
            name=name,
            permissions=permissions,
            prefix=prefix,
            service=service,
            token=token,
            schema=schema,
            expires_at=expires_at,
            last_used_at=last_used_at,
            last_used_ip=last_used_ip,
        )

        return api_key_secret_output_body
