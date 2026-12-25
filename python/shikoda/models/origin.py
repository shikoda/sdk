from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="Origin")


@_attrs_define
class Origin:
    """
    Attributes:
        id (str):
        provider (str):
        provider_name (str):
        url (str):
        attribution (str | Unset):
        author (str | Unset):
        author_url (str | Unset):
        license_ (str | Unset):
        license_url (str | Unset):
    """

    id: str
    provider: str
    provider_name: str
    url: str
    attribution: str | Unset = UNSET
    author: str | Unset = UNSET
    author_url: str | Unset = UNSET
    license_: str | Unset = UNSET
    license_url: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        provider = self.provider

        provider_name = self.provider_name

        url = self.url

        attribution = self.attribution

        author = self.author

        author_url = self.author_url

        license_ = self.license_

        license_url = self.license_url

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "provider": provider,
                "provider_name": provider_name,
                "url": url,
            }
        )
        if attribution is not UNSET:
            field_dict["attribution"] = attribution
        if author is not UNSET:
            field_dict["author"] = author
        if author_url is not UNSET:
            field_dict["author_url"] = author_url
        if license_ is not UNSET:
            field_dict["license"] = license_
        if license_url is not UNSET:
            field_dict["license_url"] = license_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        provider = d.pop("provider")

        provider_name = d.pop("provider_name")

        url = d.pop("url")

        attribution = d.pop("attribution", UNSET)

        author = d.pop("author", UNSET)

        author_url = d.pop("author_url", UNSET)

        license_ = d.pop("license", UNSET)

        license_url = d.pop("license_url", UNSET)

        origin = cls(
            id=id,
            provider=provider,
            provider_name=provider_name,
            url=url,
            attribution=attribution,
            author=author,
            author_url=author_url,
            license_=license_,
            license_url=license_url,
        )

        return origin
