from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.playlist_body_kind import PlaylistBodyKind
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.graph import Graph
    from ..models.item import Item
    from ..models.transition import Transition


T = TypeVar("T", bound="PlaylistBody")


@_attrs_define
class PlaylistBody:
    """
    Attributes:
        schema (str | Unset): A URL to the JSON Schema for this object.
        base_version (int | Unset): update-playlist: the version you changed; 409 when there's a newer one
        description (str | Unset):
        graph (Graph | Unset):
        items (list[Item] | Unset): The whole list, in order; ids are made for items without one
        kind (PlaylistBodyKind | Unset): create-playlist only (default sequence); fixed once made. A collection is
            content in order without times or transitions, for widgets, or sounds a design plays as music; screens never
            play one
        loop (bool | Unset): Start again after the last item (default true)
        name (str | Unset):
        transition (Transition | Unset):
    """

    schema: str | Unset = UNSET
    base_version: int | Unset = UNSET
    description: str | Unset = UNSET
    graph: Graph | Unset = UNSET
    items: list[Item] | Unset = UNSET
    kind: PlaylistBodyKind | Unset = UNSET
    loop: bool | Unset = UNSET
    name: str | Unset = UNSET
    transition: Transition | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        schema = self.schema

        base_version = self.base_version

        description = self.description

        graph: dict[str, Any] | Unset = UNSET
        if not isinstance(self.graph, Unset):
            graph = self.graph.to_dict()

        items: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.items, Unset):
            items = []
            for items_item_data in self.items:
                items_item = items_item_data.to_dict()
                items.append(items_item)

        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind.value

        loop = self.loop

        name = self.name

        transition: dict[str, Any] | Unset = UNSET
        if not isinstance(self.transition, Unset):
            transition = self.transition.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if base_version is not UNSET:
            field_dict["base_version"] = base_version
        if description is not UNSET:
            field_dict["description"] = description
        if graph is not UNSET:
            field_dict["graph"] = graph
        if items is not UNSET:
            field_dict["items"] = items
        if kind is not UNSET:
            field_dict["kind"] = kind
        if loop is not UNSET:
            field_dict["loop"] = loop
        if name is not UNSET:
            field_dict["name"] = name
        if transition is not UNSET:
            field_dict["transition"] = transition

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.graph import Graph  # noqa: PLC0415
        from ..models.item import Item  # noqa: PLC0415
        from ..models.transition import Transition  # noqa: PLC0415

        d = dict(src_dict)
        schema = d.pop("$schema", UNSET)

        base_version = d.pop("base_version", UNSET)

        description = d.pop("description", UNSET)

        _graph = d.pop("graph", UNSET)
        graph: Graph | Unset
        if isinstance(_graph, Unset):
            graph = UNSET
        else:
            graph = Graph.from_dict(_graph)

        _items = d.pop("items", UNSET)
        items: list[Item] | Unset = UNSET
        if _items is not UNSET:
            items = []
            for items_item_data in _items:
                items_item = Item.from_dict(items_item_data)

                items.append(items_item)

        _kind = d.pop("kind", UNSET)
        kind: PlaylistBodyKind | Unset
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = PlaylistBodyKind(_kind)

        loop = d.pop("loop", UNSET)

        name = d.pop("name", UNSET)

        _transition = d.pop("transition", UNSET)
        transition: Transition | Unset
        if isinstance(_transition, Unset):
            transition = UNSET
        else:
            transition = Transition.from_dict(_transition)

        playlist_body = cls(
            schema=schema,
            base_version=base_version,
            description=description,
            graph=graph,
            items=items,
            kind=kind,
            loop=loop,
            name=name,
            transition=transition,
        )

        return playlist_body
