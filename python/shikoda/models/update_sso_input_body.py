from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.update_sso_input_body_default_role import UpdateSSOInputBodyDefaultRole
from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateSSOInputBody")


@_attrs_define
class UpdateSSOInputBody:
    """
    Attributes:
        client_id (str):
        issuer (str): The provider's issuer: https://login.microsoftonline.com/<tenant id>/v2.0 for Microsoft Entra ID,
            https://<your org>.okta.com for Okta, https://accounts.google.com for Google Workspace
        schema (str | Unset): A URL to the JSON Schema for this object.
        client_secret (str | Unset): Needed to set it up; leave out to keep the one it has
        default_role (UpdateSSOInputBodyDefaultRole | Unset): What people get when they join by signing in; default
            viewer
        default_role_id (UUID | Unset):
        required (bool | Unset): Its domains' people must sign in with it (not its owner)
    """

    client_id: str
    issuer: str
    schema: str | Unset = UNSET
    client_secret: str | Unset = UNSET
    default_role: UpdateSSOInputBodyDefaultRole | Unset = UNSET
    default_role_id: UUID | Unset = UNSET
    required: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        client_id = self.client_id

        issuer = self.issuer

        schema = self.schema

        client_secret = self.client_secret

        default_role: str | Unset = UNSET
        if not isinstance(self.default_role, Unset):
            default_role = self.default_role.value

        default_role_id: str | Unset = UNSET
        if not isinstance(self.default_role_id, Unset):
            default_role_id = str(self.default_role_id)

        required = self.required

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "client_id": client_id,
                "issuer": issuer,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if client_secret is not UNSET:
            field_dict["client_secret"] = client_secret
        if default_role is not UNSET:
            field_dict["default_role"] = default_role
        if default_role_id is not UNSET:
            field_dict["default_role_id"] = default_role_id
        if required is not UNSET:
            field_dict["required"] = required

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        client_id = d.pop("client_id")

        issuer = d.pop("issuer")

        schema = d.pop("$schema", UNSET)

        client_secret = d.pop("client_secret", UNSET)

        _default_role = d.pop("default_role", UNSET)
        default_role: UpdateSSOInputBodyDefaultRole | Unset
        if isinstance(_default_role, Unset):
            default_role = UNSET
        else:
            default_role = UpdateSSOInputBodyDefaultRole(_default_role)

        _default_role_id = d.pop("default_role_id", UNSET)
        default_role_id: UUID | Unset
        if isinstance(_default_role_id, Unset):
            default_role_id = UNSET
        else:
            default_role_id = UUID(_default_role_id)

        required = d.pop("required", UNSET)

        update_sso_input_body = cls(
            client_id=client_id,
            issuer=issuer,
            schema=schema,
            client_secret=client_secret,
            default_role=default_role,
            default_role_id=default_role_id,
            required=required,
        )

        return update_sso_input_body
