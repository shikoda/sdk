from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.user_locale import UserLocale
from ..types import UNSET, Unset

T = TypeVar("T", bound="User")


@_attrs_define
class User:
    """
    Attributes:
        email (str):
        id (UUID):
        name (str):
        schema (str | Unset): A URL to the JSON Schema for this object.
        locale (UserLocale | Unset):
        picture_url (str | Unset):
    """

    email: str
    id: UUID
    name: str
    schema: str | Unset = UNSET
    locale: UserLocale | Unset = UNSET
    picture_url: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        email = self.email

        id = str(self.id)

        name = self.name

        schema = self.schema

        locale: str | Unset = UNSET
        if not isinstance(self.locale, Unset):
            locale = self.locale.value

        picture_url = self.picture_url

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "email": email,
                "id": id,
                "name": name,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if locale is not UNSET:
            field_dict["locale"] = locale
        if picture_url is not UNSET:
            field_dict["picture_url"] = picture_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        email = d.pop("email")

        id = UUID(d.pop("id"))

        name = d.pop("name")

        schema = d.pop("$schema", UNSET)

        _locale = d.pop("locale", UNSET)
        locale: UserLocale | Unset
        if isinstance(_locale, Unset):
            locale = UNSET
        else:
            locale = UserLocale(_locale)

        picture_url = d.pop("picture_url", UNSET)

        user = cls(
            email=email,
            id=id,
            name=name,
            schema=schema,
            locale=locale,
            picture_url=picture_url,
        )

        return user
