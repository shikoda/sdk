from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateNotificationSettingsInputBody")


@_attrs_define
class UpdateNotificationSettingsInputBody:
    """
    Attributes:
        schema (str | Unset): A URL to the JSON Schema for this object.
        email (bool | Unset):
        email_off (list[str] | None | Unset): Notification types not to email; replaces the list
    """

    schema: str | Unset = UNSET
    email: bool | Unset = UNSET
    email_off: list[str] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        schema = self.schema

        email = self.email

        email_off: list[str] | None | Unset
        if isinstance(self.email_off, Unset):
            email_off = UNSET
        elif isinstance(self.email_off, list):
            email_off = self.email_off

        else:
            email_off = self.email_off

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if email is not UNSET:
            field_dict["email"] = email
        if email_off is not UNSET:
            field_dict["email_off"] = email_off

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        schema = d.pop("$schema", UNSET)

        email = d.pop("email", UNSET)

        def _parse_email_off(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                email_off_type_0 = cast(list[str], data)

                return email_off_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        email_off = _parse_email_off(d.pop("email_off", UNSET))

        update_notification_settings_input_body = cls(
            schema=schema,
            email=email,
            email_off=email_off,
        )

        return update_notification_settings_input_body
