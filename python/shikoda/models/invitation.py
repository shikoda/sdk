from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.organization_ref import OrganizationRef
    from ..models.role_ref import RoleRef
    from ..models.team_ref import TeamRef
    from ..models.user import User


T = TypeVar("T", bound="Invitation")


@_attrs_define
class Invitation:
    """
    Attributes:
        created_at (datetime.datetime):
        email (str):
        expired (bool):
        expires_at (datetime.datetime):
        id (UUID):
        organization (OrganizationRef):
        role (RoleRef):
        teams (list[TeamRef] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
        email_failed (bool | Unset):
        emailed_at (datetime.datetime | Unset):
        invited_by (User | Unset):
    """

    created_at: datetime.datetime
    email: str
    expired: bool
    expires_at: datetime.datetime
    id: UUID
    organization: OrganizationRef
    role: RoleRef
    teams: list[TeamRef] | None
    schema: str | Unset = UNSET
    email_failed: bool | Unset = UNSET
    emailed_at: datetime.datetime | Unset = UNSET
    invited_by: User | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        created_at = self.created_at.isoformat()

        email = self.email

        expired = self.expired

        expires_at = self.expires_at.isoformat()

        id = str(self.id)

        organization = self.organization.to_dict()

        role = self.role.to_dict()

        teams: list[dict[str, Any]] | None
        if isinstance(self.teams, list):
            teams = []
            for teams_type_0_item_data in self.teams:
                teams_type_0_item = teams_type_0_item_data.to_dict()
                teams.append(teams_type_0_item)

        else:
            teams = self.teams

        schema = self.schema

        email_failed = self.email_failed

        emailed_at: str | Unset = UNSET
        if not isinstance(self.emailed_at, Unset):
            emailed_at = self.emailed_at.isoformat()

        invited_by: dict[str, Any] | Unset = UNSET
        if not isinstance(self.invited_by, Unset):
            invited_by = self.invited_by.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "created_at": created_at,
                "email": email,
                "expired": expired,
                "expires_at": expires_at,
                "id": id,
                "organization": organization,
                "role": role,
                "teams": teams,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if email_failed is not UNSET:
            field_dict["email_failed"] = email_failed
        if emailed_at is not UNSET:
            field_dict["emailed_at"] = emailed_at
        if invited_by is not UNSET:
            field_dict["invited_by"] = invited_by

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.organization_ref import OrganizationRef  # noqa: PLC0415
        from ..models.role_ref import RoleRef  # noqa: PLC0415
        from ..models.team_ref import TeamRef  # noqa: PLC0415
        from ..models.user import User  # noqa: PLC0415

        d = dict(src_dict)
        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        email = d.pop("email")

        expired = d.pop("expired")

        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))

        id = UUID(d.pop("id"))

        organization = OrganizationRef.from_dict(d.pop("organization"))

        role = RoleRef.from_dict(d.pop("role"))

        def _parse_teams(data: object) -> list[TeamRef] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                teams_type_0 = []
                _teams_type_0 = data
                for teams_type_0_item_data in _teams_type_0:
                    teams_type_0_item = TeamRef.from_dict(teams_type_0_item_data)

                    teams_type_0.append(teams_type_0_item)

                return teams_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[TeamRef] | None, data)

        teams = _parse_teams(d.pop("teams"))

        schema = d.pop("$schema", UNSET)

        email_failed = d.pop("email_failed", UNSET)

        _emailed_at = d.pop("emailed_at", UNSET)
        emailed_at: datetime.datetime | Unset
        if isinstance(_emailed_at, Unset):
            emailed_at = UNSET
        else:
            emailed_at = datetime.datetime.fromisoformat(_emailed_at)

        _invited_by = d.pop("invited_by", UNSET)
        invited_by: User | Unset
        if isinstance(_invited_by, Unset):
            invited_by = UNSET
        else:
            invited_by = User.from_dict(_invited_by)

        invitation = cls(
            created_at=created_at,
            email=email,
            expired=expired,
            expires_at=expires_at,
            id=id,
            organization=organization,
            role=role,
            teams=teams,
            schema=schema,
            email_failed=email_failed,
            emailed_at=emailed_at,
            invited_by=invited_by,
        )

        return invitation
