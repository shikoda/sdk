from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="OrgPartner")


@_attrs_define
class OrgPartner:
    """
    Attributes:
        id (UUID):
        name (str):
        domain (str | Unset): Its own address, once it's served (the app is used there)
        picture_url (str | Unset): Its square picture; none shows its initial
    """

    id: UUID
    name: str
    domain: str | Unset = UNSET
    picture_url: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        name = self.name

        domain = self.domain

        picture_url = self.picture_url

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "name": name,
            }
        )
        if domain is not UNSET:
            field_dict["domain"] = domain
        if picture_url is not UNSET:
            field_dict["picture_url"] = picture_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        name = d.pop("name")

        domain = d.pop("domain", UNSET)

        picture_url = d.pop("picture_url", UNSET)

        org_partner = cls(
            id=id,
            name=name,
            domain=domain,
            picture_url=picture_url,
        )

        return org_partner
