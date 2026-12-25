from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..models.library_playlist_kind import LibraryPlaylistKind
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.author_ref import AuthorRef
    from ..models.graph_view import GraphView
    from ..models.playlist_item import PlaylistItem
    from ..models.skipped import Skipped
    from ..models.transition import Transition


T = TypeVar("T", bound="LibraryPlaylist")


@_attrs_define
class LibraryPlaylist:
    """
    Attributes:
        created_at (datetime.datetime):
        duration_ms (int): One time through; 0 for graphs (it depends on the path)
        id (UUID):
        item_count (int): Items, or a graph's nodes
        kind (LibraryPlaylistKind):
        loop (bool):
        name (str):
        thumbnails (list[str] | None): The first items' thumbnails
        transition (Transition):
        updated_at (datetime.datetime): When this version was saved
        version (int): The latest version's number (on get-playlist-version: this one's)
        schema (str | Unset): A URL to the JSON Schema for this object.
        description (str | Unset):
        graph (GraphView | Unset):
        in_use (bool | Unset): Something uses it: a deployment live or still to start, or a design or schedule that
            plays it (what delete-playlist refuses on)
        items (list[PlaylistItem] | None | Unset):
        live_on (int | Unset): Screens showing a deployment of it now (any version)
        open_deployments (int | Unset): Its deployments that are live or still to start
        saved_by (AuthorRef | Unset):
        skipped (list[Skipped] | None | Unset): Items screens couldn't show yet (latest version only)
        used_by (int | Unset): Playlists and designs that play it
    """

    created_at: datetime.datetime
    duration_ms: int
    id: UUID
    item_count: int
    kind: LibraryPlaylistKind
    loop: bool
    name: str
    thumbnails: list[str] | None
    transition: Transition
    updated_at: datetime.datetime
    version: int
    schema: str | Unset = UNSET
    description: str | Unset = UNSET
    graph: GraphView | Unset = UNSET
    in_use: bool | Unset = UNSET
    items: list[PlaylistItem] | None | Unset = UNSET
    live_on: int | Unset = UNSET
    open_deployments: int | Unset = UNSET
    saved_by: AuthorRef | Unset = UNSET
    skipped: list[Skipped] | None | Unset = UNSET
    used_by: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        created_at = self.created_at.isoformat()

        duration_ms = self.duration_ms

        id = str(self.id)

        item_count = self.item_count

        kind = self.kind.value

        loop = self.loop

        name = self.name

        thumbnails: list[str] | None
        if isinstance(self.thumbnails, list):
            thumbnails = self.thumbnails

        else:
            thumbnails = self.thumbnails

        transition = self.transition.to_dict()

        updated_at = self.updated_at.isoformat()

        version = self.version

        schema = self.schema

        description = self.description

        graph: dict[str, Any] | Unset = UNSET
        if not isinstance(self.graph, Unset):
            graph = self.graph.to_dict()

        in_use = self.in_use

        items: list[dict[str, Any]] | None | Unset
        if isinstance(self.items, Unset):
            items = UNSET
        elif isinstance(self.items, list):
            items = []
            for items_type_0_item_data in self.items:
                items_type_0_item = items_type_0_item_data.to_dict()
                items.append(items_type_0_item)

        else:
            items = self.items

        live_on = self.live_on

        open_deployments = self.open_deployments

        saved_by: dict[str, Any] | Unset = UNSET
        if not isinstance(self.saved_by, Unset):
            saved_by = self.saved_by.to_dict()

        skipped: list[dict[str, Any]] | None | Unset
        if isinstance(self.skipped, Unset):
            skipped = UNSET
        elif isinstance(self.skipped, list):
            skipped = []
            for skipped_type_0_item_data in self.skipped:
                skipped_type_0_item = skipped_type_0_item_data.to_dict()
                skipped.append(skipped_type_0_item)

        else:
            skipped = self.skipped

        used_by = self.used_by

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "created_at": created_at,
                "duration_ms": duration_ms,
                "id": id,
                "item_count": item_count,
                "kind": kind,
                "loop": loop,
                "name": name,
                "thumbnails": thumbnails,
                "transition": transition,
                "updated_at": updated_at,
                "version": version,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if description is not UNSET:
            field_dict["description"] = description
        if graph is not UNSET:
            field_dict["graph"] = graph
        if in_use is not UNSET:
            field_dict["in_use"] = in_use
        if items is not UNSET:
            field_dict["items"] = items
        if live_on is not UNSET:
            field_dict["live_on"] = live_on
        if open_deployments is not UNSET:
            field_dict["open_deployments"] = open_deployments
        if saved_by is not UNSET:
            field_dict["saved_by"] = saved_by
        if skipped is not UNSET:
            field_dict["skipped"] = skipped
        if used_by is not UNSET:
            field_dict["used_by"] = used_by

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.author_ref import AuthorRef  # noqa: PLC0415
        from ..models.graph_view import GraphView  # noqa: PLC0415
        from ..models.playlist_item import PlaylistItem  # noqa: PLC0415
        from ..models.skipped import Skipped  # noqa: PLC0415
        from ..models.transition import Transition  # noqa: PLC0415

        d = dict(src_dict)
        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        duration_ms = d.pop("duration_ms")

        id = UUID(d.pop("id"))

        item_count = d.pop("item_count")

        kind = LibraryPlaylistKind(d.pop("kind"))

        loop = d.pop("loop")

        name = d.pop("name")

        def _parse_thumbnails(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                thumbnails_type_0 = cast(list[str], data)

                return thumbnails_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        thumbnails = _parse_thumbnails(d.pop("thumbnails"))

        transition = Transition.from_dict(d.pop("transition"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        version = d.pop("version")

        schema = d.pop("$schema", UNSET)

        description = d.pop("description", UNSET)

        _graph = d.pop("graph", UNSET)
        graph: GraphView | Unset
        if isinstance(_graph, Unset):
            graph = UNSET
        else:
            graph = GraphView.from_dict(_graph)

        in_use = d.pop("in_use", UNSET)

        def _parse_items(data: object) -> list[PlaylistItem] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                items_type_0 = []
                _items_type_0 = data
                for items_type_0_item_data in _items_type_0:
                    items_type_0_item = PlaylistItem.from_dict(items_type_0_item_data)

                    items_type_0.append(items_type_0_item)

                return items_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[PlaylistItem] | None | Unset, data)

        items = _parse_items(d.pop("items", UNSET))

        live_on = d.pop("live_on", UNSET)

        open_deployments = d.pop("open_deployments", UNSET)

        _saved_by = d.pop("saved_by", UNSET)
        saved_by: AuthorRef | Unset
        if isinstance(_saved_by, Unset):
            saved_by = UNSET
        else:
            saved_by = AuthorRef.from_dict(_saved_by)

        def _parse_skipped(data: object) -> list[Skipped] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                skipped_type_0 = []
                _skipped_type_0 = data
                for skipped_type_0_item_data in _skipped_type_0:
                    skipped_type_0_item = Skipped.from_dict(skipped_type_0_item_data)

                    skipped_type_0.append(skipped_type_0_item)

                return skipped_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[Skipped] | None | Unset, data)

        skipped = _parse_skipped(d.pop("skipped", UNSET))

        used_by = d.pop("used_by", UNSET)

        library_playlist = cls(
            created_at=created_at,
            duration_ms=duration_ms,
            id=id,
            item_count=item_count,
            kind=kind,
            loop=loop,
            name=name,
            thumbnails=thumbnails,
            transition=transition,
            updated_at=updated_at,
            version=version,
            schema=schema,
            description=description,
            graph=graph,
            in_use=in_use,
            items=items,
            live_on=live_on,
            open_deployments=open_deployments,
            saved_by=saved_by,
            skipped=skipped,
            used_by=used_by,
        )

        return library_playlist
