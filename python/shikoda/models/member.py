from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..models.member_locale import MemberLocale
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.member_account import MemberAccount
    from ..models.role_ref import RoleRef
    from ..models.team_ref import TeamRef


T = TypeVar("T", bound="Member")


@_attrs_define
class Member:
    """
    Attributes:
        added_at (datetime.datetime):
        email (str):
        id (UUID):
        name (str):
        role (RoleRef):
        teams (list[TeamRef] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
        account (MemberAccount | Unset):
        locale (MemberLocale | Unset):
        owner (bool | Unset):
        picture_url (str | Unset):
    """

    added_at: datetime.datetime
    email: str
    id: UUID
    name: str
    role: RoleRef
    teams: list[TeamRef] | None
    schema: str | Unset = UNSET
    account: MemberAccount | Unset = UNSET
    locale: MemberLocale | Unset = UNSET
    owner: bool | Unset = UNSET
    picture_url: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        added_at = self.added_at.isoformat()

        email = self.email

        id = str(self.id)

        name = self.name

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

        account: dict[str, Any] | Unset = UNSET
        if not isinstance(self.account, Unset):
            account = self.account.to_dict()

        locale: str | Unset = UNSET
        if not isinstance(self.locale, Unset):
            locale = self.locale.value

        owner = self.owner

        picture_url = self.picture_url

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "added_at": added_at,
                "email": email,
                "id": id,
                "name": name,
                "role": role,
                "teams": teams,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if account is not UNSET:
            field_dict["account"] = account
        if locale is not UNSET:
            field_dict["locale"] = locale
        if owner is not UNSET:
            field_dict["owner"] = owner
        if picture_url is not UNSET:
            field_dict["picture_url"] = picture_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.member_account import MemberAccount  # noqa: PLC0415
        from ..models.role_ref import RoleRef  # noqa: PLC0415
        from ..models.team_ref import TeamRef  # noqa: PLC0415

        d = dict(src_dict)
        added_at = datetime.datetime.fromisoformat(d.pop("added_at"))

        email = d.pop("email")

        id = UUID(d.pop("id"))

        name = d.pop("name")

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

        _account = d.pop("account", UNSET)
        account: MemberAccount | Unset
        if isinstance(_account, Unset):
            account = UNSET
        else:
            account = MemberAccount.from_dict(_account)

        _locale = d.pop("locale", UNSET)
        locale: MemberLocale | Unset
        if isinstance(_locale, Unset):
            locale = UNSET
        else:
            locale = MemberLocale(_locale)

        owner = d.pop("owner", UNSET)

        picture_url = d.pop("picture_url", UNSET)

        member = cls(
            added_at=added_at,
            email=email,
            id=id,
            name=name,
            role=role,
            teams=teams,
            schema=schema,
            account=account,
            locale=locale,
            owner=owner,
            picture_url=picture_url,
        )

        return member
