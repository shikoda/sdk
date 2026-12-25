from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.audit_action_count import AuditActionCount
    from ..models.audit_actor_count import AuditActorCount
    from ..models.location_ref import LocationRef


T = TypeVar("T", bound="AuditFiltersOutputBody")


@_attrs_define
class AuditFiltersOutputBody:
    """
    Attributes:
        actions (list[AuditActionCount] | None): Every action, grouped, with how many entries each
        actors (list[AuditActorCount] | None): Everyone who made a change, most changes first
        locations (list[LocationRef] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    actions: list[AuditActionCount] | None
    actors: list[AuditActorCount] | None
    locations: list[LocationRef] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        actions: list[dict[str, Any]] | None
        if isinstance(self.actions, list):
            actions = []
            for actions_type_0_item_data in self.actions:
                actions_type_0_item = actions_type_0_item_data.to_dict()
                actions.append(actions_type_0_item)

        else:
            actions = self.actions

        actors: list[dict[str, Any]] | None
        if isinstance(self.actors, list):
            actors = []
            for actors_type_0_item_data in self.actors:
                actors_type_0_item = actors_type_0_item_data.to_dict()
                actors.append(actors_type_0_item)

        else:
            actors = self.actors

        locations: list[dict[str, Any]] | None
        if isinstance(self.locations, list):
            locations = []
            for locations_type_0_item_data in self.locations:
                locations_type_0_item = locations_type_0_item_data.to_dict()
                locations.append(locations_type_0_item)

        else:
            locations = self.locations

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "actions": actions,
                "actors": actors,
                "locations": locations,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.audit_action_count import AuditActionCount  # noqa: PLC0415
        from ..models.audit_actor_count import AuditActorCount  # noqa: PLC0415
        from ..models.location_ref import LocationRef  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_actions(data: object) -> list[AuditActionCount] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                actions_type_0 = []
                _actions_type_0 = data
                for actions_type_0_item_data in _actions_type_0:
                    actions_type_0_item = AuditActionCount.from_dict(actions_type_0_item_data)

                    actions_type_0.append(actions_type_0_item)

                return actions_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[AuditActionCount] | None, data)

        actions = _parse_actions(d.pop("actions"))

        def _parse_actors(data: object) -> list[AuditActorCount] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                actors_type_0 = []
                _actors_type_0 = data
                for actors_type_0_item_data in _actors_type_0:
                    actors_type_0_item = AuditActorCount.from_dict(actors_type_0_item_data)

                    actors_type_0.append(actors_type_0_item)

                return actors_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[AuditActorCount] | None, data)

        actors = _parse_actors(d.pop("actors"))

        def _parse_locations(data: object) -> list[LocationRef] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                locations_type_0 = []
                _locations_type_0 = data
                for locations_type_0_item_data in _locations_type_0:
                    locations_type_0_item = LocationRef.from_dict(locations_type_0_item_data)

                    locations_type_0.append(locations_type_0_item)

                return locations_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[LocationRef] | None, data)

        locations = _parse_locations(d.pop("locations"))

        schema = d.pop("$schema", UNSET)

        audit_filters_output_body = cls(
            actions=actions,
            actors=actors,
            locations=locations,
            schema=schema,
        )

        return audit_filters_output_body
