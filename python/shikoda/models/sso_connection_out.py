from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.sso_connection_out_default_role import SSOConnectionOutDefaultRole
from ..models.sso_connection_out_failure import SSOConnectionOutFailure
from ..types import UNSET, Unset

T = TypeVar("T", bound="SSOConnectionOut")


@_attrs_define
class SSOConnectionOut:
    """
    Attributes:
        client_id (str):
        created_at (datetime.datetime):
        default_role (SSOConnectionOutDefaultRole):
        issuer (str):
        required (bool):
        updated_at (datetime.datetime):
        default_role_id (UUID | Unset):
        failed_at (datetime.datetime | Unset):
        failure (SSOConnectionOutFailure | Unset):
        signed_in_at (datetime.datetime | Unset):
    """

    client_id: str
    created_at: datetime.datetime
    default_role: SSOConnectionOutDefaultRole
    issuer: str
    required: bool
    updated_at: datetime.datetime
    default_role_id: UUID | Unset = UNSET
    failed_at: datetime.datetime | Unset = UNSET
    failure: SSOConnectionOutFailure | Unset = UNSET
    signed_in_at: datetime.datetime | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        client_id = self.client_id

        created_at = self.created_at.isoformat()

        default_role = self.default_role.value

        issuer = self.issuer

        required = self.required

        updated_at = self.updated_at.isoformat()

        default_role_id: str | Unset = UNSET
        if not isinstance(self.default_role_id, Unset):
            default_role_id = str(self.default_role_id)

        failed_at: str | Unset = UNSET
        if not isinstance(self.failed_at, Unset):
            failed_at = self.failed_at.isoformat()

        failure: str | Unset = UNSET
        if not isinstance(self.failure, Unset):
            failure = self.failure.value

        signed_in_at: str | Unset = UNSET
        if not isinstance(self.signed_in_at, Unset):
            signed_in_at = self.signed_in_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "client_id": client_id,
                "created_at": created_at,
                "default_role": default_role,
                "issuer": issuer,
                "required": required,
                "updated_at": updated_at,
            }
        )
        if default_role_id is not UNSET:
            field_dict["default_role_id"] = default_role_id
        if failed_at is not UNSET:
            field_dict["failed_at"] = failed_at
        if failure is not UNSET:
            field_dict["failure"] = failure
        if signed_in_at is not UNSET:
            field_dict["signed_in_at"] = signed_in_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        client_id = d.pop("client_id")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        default_role = SSOConnectionOutDefaultRole(d.pop("default_role"))

        issuer = d.pop("issuer")

        required = d.pop("required")

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        _default_role_id = d.pop("default_role_id", UNSET)
        default_role_id: UUID | Unset
        if isinstance(_default_role_id, Unset):
            default_role_id = UNSET
        else:
            default_role_id = UUID(_default_role_id)

        _failed_at = d.pop("failed_at", UNSET)
        failed_at: datetime.datetime | Unset
        if isinstance(_failed_at, Unset):
            failed_at = UNSET
        else:
            failed_at = datetime.datetime.fromisoformat(_failed_at)

        _failure = d.pop("failure", UNSET)
        failure: SSOConnectionOutFailure | Unset
        if isinstance(_failure, Unset):
            failure = UNSET
        else:
            failure = SSOConnectionOutFailure(_failure)

        _signed_in_at = d.pop("signed_in_at", UNSET)
        signed_in_at: datetime.datetime | Unset
        if isinstance(_signed_in_at, Unset):
            signed_in_at = UNSET
        else:
            signed_in_at = datetime.datetime.fromisoformat(_signed_in_at)

        sso_connection_out = cls(
            client_id=client_id,
            created_at=created_at,
            default_role=default_role,
            issuer=issuer,
            required=required,
            updated_at=updated_at,
            default_role_id=default_role_id,
            failed_at=failed_at,
            failure=failure,
            signed_in_at=signed_in_at,
        )

        return sso_connection_out
