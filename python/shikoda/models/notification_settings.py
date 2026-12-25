from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="NotificationSettings")


@_attrs_define
class NotificationSettings:
    """
    Attributes:
        email (bool): Also email notifications (being added to an organization always is)
        email_off (list[str] | None): Notification types not emailed, even with email on
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    email: bool
    email_off: list[str] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        email = self.email

        email_off: list[str] | None
        if isinstance(self.email_off, list):
            email_off = self.email_off

        else:
            email_off = self.email_off

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "email": email,
                "email_off": email_off,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        email = d.pop("email")

        def _parse_email_off(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                email_off_type_0 = cast(list[str], data)

                return email_off_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        email_off = _parse_email_off(d.pop("email_off"))

        schema = d.pop("$schema", UNSET)

        notification_settings = cls(
            email=email,
            email_off=email_off,
            schema=schema,
        )

        return notification_settings
