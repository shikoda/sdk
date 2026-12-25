from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

T = TypeVar("T", bound="DeliveryDeployment")


@_attrs_define
class DeliveryDeployment:
    """
    Attributes:
        display_off (int): Minutes the player ran but the display was off
        id (UUID):
        kind (str): What it shows: playlist, schedule, content, maintenance or alert
        name (str):
        offline (int): Minutes the player sent nothing for: offline, switched off or not running
        other (int): Minutes the screen showed something else: still downloading it, or a player that can't play it
        planned (int): Minutes it should have been on screen
        played (int): Minutes the screen said it showed it, display not off
        screens (int): Screens it was planned on
    """

    display_off: int
    id: UUID
    kind: str
    name: str
    offline: int
    other: int
    planned: int
    played: int
    screens: int

    def to_dict(self) -> dict[str, Any]:
        display_off = self.display_off

        id = str(self.id)

        kind = self.kind

        name = self.name

        offline = self.offline

        other = self.other

        planned = self.planned

        played = self.played

        screens = self.screens

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "display_off": display_off,
                "id": id,
                "kind": kind,
                "name": name,
                "offline": offline,
                "other": other,
                "planned": planned,
                "played": played,
                "screens": screens,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        display_off = d.pop("display_off")

        id = UUID(d.pop("id"))

        kind = d.pop("kind")

        name = d.pop("name")

        offline = d.pop("offline")

        other = d.pop("other")

        planned = d.pop("planned")

        played = d.pop("played")

        screens = d.pop("screens")

        delivery_deployment = cls(
            display_off=display_off,
            id=id,
            kind=kind,
            name=name,
            offline=offline,
            other=other,
            planned=planned,
            played=played,
            screens=screens,
        )

        return delivery_deployment
