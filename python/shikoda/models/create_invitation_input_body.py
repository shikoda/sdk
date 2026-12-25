from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateInvitationInputBody")


@_attrs_define
class CreateInvitationInputBody:
    """
    Attributes:
        email (str):
        schema (str | Unset): A URL to the JSON Schema for this object.
        role (str | Unset): admin, member, viewer, none, or a custom role's id (default member)
        team_ids (list[str] | None | Unset): Teams they join when they accept
    """

    email: str
    schema: str | Unset = UNSET
    role: str | Unset = UNSET
    team_ids: list[str] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        email = self.email

        schema = self.schema

        role = self.role

        team_ids: list[str] | None | Unset
        if isinstance(self.team_ids, Unset):
            team_ids = UNSET
        elif isinstance(self.team_ids, list):
            team_ids = self.team_ids

        else:
            team_ids = self.team_ids

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "email": email,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if role is not UNSET:
            field_dict["role"] = role
        if team_ids is not UNSET:
            field_dict["team_ids"] = team_ids

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        email = d.pop("email")

        schema = d.pop("$schema", UNSET)

        role = d.pop("role", UNSET)

        def _parse_team_ids(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                team_ids_type_0 = cast(list[str], data)

                return team_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        team_ids = _parse_team_ids(d.pop("team_ids", UNSET))

        create_invitation_input_body = cls(
            email=email,
            schema=schema,
            role=role,
            team_ids=team_ids,
        )

        return create_invitation_input_body
