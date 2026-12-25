from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.integration_category import IntegrationCategory
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.user import User


T = TypeVar("T", bound="Integration")


@_attrs_define
class Integration:
    """
    Attributes:
        category (IntegrationCategory):
        description (str):
        enabled (bool):
        key (str):
        managed (bool): Staff (Shikoda's or the organization's partner's) turn it on and set it up; the organization
            can't change it
        name (str):
        summary (str):
        schema (str | Unset): A URL to the JSON Schema for this object.
        enabled_at (datetime.datetime | Unset):
        enabled_by (User | Unset):
        managed_by (str | Unset): Managed ones: the organization's partner's name, or Shikoda
        options (Any | Unset):
        settings (Any | Unset):
    """

    category: IntegrationCategory
    description: str
    enabled: bool
    key: str
    managed: bool
    name: str
    summary: str
    schema: str | Unset = UNSET
    enabled_at: datetime.datetime | Unset = UNSET
    enabled_by: User | Unset = UNSET
    managed_by: str | Unset = UNSET
    options: Any | Unset = UNSET
    settings: Any | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        category = self.category.value

        description = self.description

        enabled = self.enabled

        key = self.key

        managed = self.managed

        name = self.name

        summary = self.summary

        schema = self.schema

        enabled_at: str | Unset = UNSET
        if not isinstance(self.enabled_at, Unset):
            enabled_at = self.enabled_at.isoformat()

        enabled_by: dict[str, Any] | Unset = UNSET
        if not isinstance(self.enabled_by, Unset):
            enabled_by = self.enabled_by.to_dict()

        managed_by = self.managed_by

        options = self.options

        settings = self.settings

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "category": category,
                "description": description,
                "enabled": enabled,
                "key": key,
                "managed": managed,
                "name": name,
                "summary": summary,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if enabled_at is not UNSET:
            field_dict["enabled_at"] = enabled_at
        if enabled_by is not UNSET:
            field_dict["enabled_by"] = enabled_by
        if managed_by is not UNSET:
            field_dict["managed_by"] = managed_by
        if options is not UNSET:
            field_dict["options"] = options
        if settings is not UNSET:
            field_dict["settings"] = settings

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.user import User  # noqa: PLC0415

        d = dict(src_dict)
        category = IntegrationCategory(d.pop("category"))

        description = d.pop("description")

        enabled = d.pop("enabled")

        key = d.pop("key")

        managed = d.pop("managed")

        name = d.pop("name")

        summary = d.pop("summary")

        schema = d.pop("$schema", UNSET)

        _enabled_at = d.pop("enabled_at", UNSET)
        enabled_at: datetime.datetime | Unset
        if isinstance(_enabled_at, Unset):
            enabled_at = UNSET
        else:
            enabled_at = datetime.datetime.fromisoformat(_enabled_at)

        _enabled_by = d.pop("enabled_by", UNSET)
        enabled_by: User | Unset
        if isinstance(_enabled_by, Unset):
            enabled_by = UNSET
        else:
            enabled_by = User.from_dict(_enabled_by)

        managed_by = d.pop("managed_by", UNSET)

        options = d.pop("options", UNSET)

        settings = d.pop("settings", UNSET)

        integration = cls(
            category=category,
            description=description,
            enabled=enabled,
            key=key,
            managed=managed,
            name=name,
            summary=summary,
            schema=schema,
            enabled_at=enabled_at,
            enabled_by=enabled_by,
            managed_by=managed_by,
            options=options,
            settings=settings,
        )

        return integration
