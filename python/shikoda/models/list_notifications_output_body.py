from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.notification import Notification


T = TypeVar("T", bound="ListNotificationsOutputBody")


@_attrs_define
class ListNotificationsOutputBody:
    """
    Attributes:
        next_ (bool): There are older ones
        notifications (list[Notification] | None):
        unread (int): All unread notifications, not just this page
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    next_: bool
    notifications: list[Notification] | None
    unread: int
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        next_ = self.next_

        notifications: list[dict[str, Any]] | None
        if isinstance(self.notifications, list):
            notifications = []
            for notifications_type_0_item_data in self.notifications:
                notifications_type_0_item = notifications_type_0_item_data.to_dict()
                notifications.append(notifications_type_0_item)

        else:
            notifications = self.notifications

        unread = self.unread

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "next": next_,
                "notifications": notifications,
                "unread": unread,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.notification import Notification  # noqa: PLC0415

        d = dict(src_dict)
        next_ = d.pop("next")

        def _parse_notifications(data: object) -> list[Notification] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                notifications_type_0 = []
                _notifications_type_0 = data
                for notifications_type_0_item_data in _notifications_type_0:
                    notifications_type_0_item = Notification.from_dict(notifications_type_0_item_data)

                    notifications_type_0.append(notifications_type_0_item)

                return notifications_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[Notification] | None, data)

        notifications = _parse_notifications(d.pop("notifications"))

        unread = d.pop("unread")

        schema = d.pop("$schema", UNSET)

        list_notifications_output_body = cls(
            next_=next_,
            notifications=notifications,
            unread=unread,
            schema=schema,
        )

        return list_notifications_output_body
