from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.player_event import PlayerEvent


T = TypeVar("T", bound="PlayerEventsOutputBody")


@_attrs_define
class PlayerEventsOutputBody:
    """
    Attributes:
        events (list[PlayerEvent] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    events: list[PlayerEvent] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        events: list[dict[str, Any]] | None
        if isinstance(self.events, list):
            events = []
            for events_type_0_item_data in self.events:
                events_type_0_item = events_type_0_item_data.to_dict()
                events.append(events_type_0_item)

        else:
            events = self.events

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "events": events,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.player_event import PlayerEvent  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_events(data: object) -> list[PlayerEvent] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                events_type_0 = []
                _events_type_0 = data
                for events_type_0_item_data in _events_type_0:
                    events_type_0_item = PlayerEvent.from_dict(events_type_0_item_data)

                    events_type_0.append(events_type_0_item)

                return events_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[PlayerEvent] | None, data)

        events = _parse_events(d.pop("events"))

        schema = d.pop("$schema", UNSET)

        player_events_output_body = cls(
            events=events,
            schema=schema,
        )

        return player_events_output_body
