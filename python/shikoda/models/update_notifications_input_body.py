from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.update_notifications_input_body_action import UpdateNotificationsInputBodyAction
from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateNotificationsInputBody")


@_attrs_define
class UpdateNotificationsInputBody:
    """
    Attributes:
        action (UpdateNotificationsInputBodyAction):
        schema (str | Unset): A URL to the JSON Schema for this object.
        all_ (bool | Unset): All of your notifications
        ids (list[str] | None | Unset): Which ones; or set all
    """

    action: UpdateNotificationsInputBodyAction
    schema: str | Unset = UNSET
    all_: bool | Unset = UNSET
    ids: list[str] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        action = self.action.value

        schema = self.schema

        all_ = self.all_

        ids: list[str] | None | Unset
        if isinstance(self.ids, Unset):
            ids = UNSET
        elif isinstance(self.ids, list):
            ids = self.ids

        else:
            ids = self.ids

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "action": action,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if all_ is not UNSET:
            field_dict["all"] = all_
        if ids is not UNSET:
            field_dict["ids"] = ids

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        action = UpdateNotificationsInputBodyAction(d.pop("action"))

        schema = d.pop("$schema", UNSET)

        all_ = d.pop("all", UNSET)

        def _parse_ids(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                ids_type_0 = cast(list[str], data)

                return ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        ids = _parse_ids(d.pop("ids", UNSET))

        update_notifications_input_body = cls(
            action=action,
            schema=schema,
            all_=all_,
            ids=ids,
        )

        return update_notifications_input_body
