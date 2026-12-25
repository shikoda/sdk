from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..models.design_output_body_kind import DesignOutputBodyKind
from ..models.design_output_body_status import DesignOutputBodyStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.canva_link import CanvaLink
    from ..models.content_edits import ContentEdits
    from ..models.design_output_body_component_latest import DesignOutputBodyComponentLatest
    from ..models.font_info import FontInfo
    from ..models.origin import Origin
    from ..models.rendition import Rendition
    from ..models.user import User


T = TypeVar("T", bound="DesignOutputBody")


@_attrs_define
class DesignOutputBody:
    """
    Attributes:
        component_latest (DesignOutputBodyComponentLatest):
        created_at (datetime.datetime):
        document (Any):
        document_version (int):
        id (UUID):
        kind (DesignOutputBodyKind):
        name (str):
        organization_id (UUID):
        renditions (list[Rendition] | None):
        searchable (bool): Processed for search by meaning
        status (DesignOutputBodyStatus): Screens can play it once ready
        tags (list[str] | None):
        updated_at (datetime.datetime):
        usage_count (int): How many things use it (playlists for now); it can't be deleted while any do
        version (int): Its latest version (list-content-versions); 0 until processing first ends
        schema (str | Unset): A URL to the JSON Schema for this object.
        added_by (User | Unset):
        canva (CanvaLink | Unset):
        content_type (str | Unset): The original's
        created_by (UUID | Unset):
        describing (bool | Unset): AI is describing it (after processing, or describe-content)
        description (str | Unset): Written by AI from what it shows
        duration_ms (int | Unset):
        edits (ContentEdits | Unset):
        embeddable (bool | Unset): A web page: whether it can be shown inside other pages (screens show it in a frame).
            When false, screens show snapshot_url instead
        error (str | Unset):
        font (FontInfo | Unset):
        height (int | Unset):
        origin (Origin | Unset):
        original_name (str | Unset):
        original_url (str | Unset):
        size (int | Unset): The original's, in bytes
        snapshot_url (str | Unset): A web page's screenshot at 1920×1080
        source_url (str | Unset): A web page's address, or where an imported file came from
        template (bool | Unset): A design the organization's people start new ones from (create-design with template)
        thumbnail_url (str | Unset):
        url (str | Unset):
        visible_text (str | Unset): The text it shows, read by AI
        width (int | Unset):
    """

    component_latest: DesignOutputBodyComponentLatest
    created_at: datetime.datetime
    document: Any
    document_version: int
    id: UUID
    kind: DesignOutputBodyKind
    name: str
    organization_id: UUID
    renditions: list[Rendition] | None
    searchable: bool
    status: DesignOutputBodyStatus
    tags: list[str] | None
    updated_at: datetime.datetime
    usage_count: int
    version: int
    schema: str | Unset = UNSET
    added_by: User | Unset = UNSET
    canva: CanvaLink | Unset = UNSET
    content_type: str | Unset = UNSET
    created_by: UUID | Unset = UNSET
    describing: bool | Unset = UNSET
    description: str | Unset = UNSET
    duration_ms: int | Unset = UNSET
    edits: ContentEdits | Unset = UNSET
    embeddable: bool | Unset = UNSET
    error: str | Unset = UNSET
    font: FontInfo | Unset = UNSET
    height: int | Unset = UNSET
    origin: Origin | Unset = UNSET
    original_name: str | Unset = UNSET
    original_url: str | Unset = UNSET
    size: int | Unset = UNSET
    snapshot_url: str | Unset = UNSET
    source_url: str | Unset = UNSET
    template: bool | Unset = UNSET
    thumbnail_url: str | Unset = UNSET
    url: str | Unset = UNSET
    visible_text: str | Unset = UNSET
    width: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        component_latest = self.component_latest.to_dict()

        created_at = self.created_at.isoformat()

        document = self.document

        document_version = self.document_version

        id = str(self.id)

        kind = self.kind.value

        name = self.name

        organization_id = str(self.organization_id)

        renditions: list[dict[str, Any]] | None
        if isinstance(self.renditions, list):
            renditions = []
            for renditions_type_0_item_data in self.renditions:
                renditions_type_0_item = renditions_type_0_item_data.to_dict()
                renditions.append(renditions_type_0_item)

        else:
            renditions = self.renditions

        searchable = self.searchable

        status = self.status.value

        tags: list[str] | None
        if isinstance(self.tags, list):
            tags = self.tags

        else:
            tags = self.tags

        updated_at = self.updated_at.isoformat()

        usage_count = self.usage_count

        version = self.version

        schema = self.schema

        added_by: dict[str, Any] | Unset = UNSET
        if not isinstance(self.added_by, Unset):
            added_by = self.added_by.to_dict()

        canva: dict[str, Any] | Unset = UNSET
        if not isinstance(self.canva, Unset):
            canva = self.canva.to_dict()

        content_type = self.content_type

        created_by: str | Unset = UNSET
        if not isinstance(self.created_by, Unset):
            created_by = str(self.created_by)

        describing = self.describing

        description = self.description

        duration_ms = self.duration_ms

        edits: dict[str, Any] | Unset = UNSET
        if not isinstance(self.edits, Unset):
            edits = self.edits.to_dict()

        embeddable = self.embeddable

        error = self.error

        font: dict[str, Any] | Unset = UNSET
        if not isinstance(self.font, Unset):
            font = self.font.to_dict()

        height = self.height

        origin: dict[str, Any] | Unset = UNSET
        if not isinstance(self.origin, Unset):
            origin = self.origin.to_dict()

        original_name = self.original_name

        original_url = self.original_url

        size = self.size

        snapshot_url = self.snapshot_url

        source_url = self.source_url

        template = self.template

        thumbnail_url = self.thumbnail_url

        url = self.url

        visible_text = self.visible_text

        width = self.width

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "component_latest": component_latest,
                "created_at": created_at,
                "document": document,
                "document_version": document_version,
                "id": id,
                "kind": kind,
                "name": name,
                "organization_id": organization_id,
                "renditions": renditions,
                "searchable": searchable,
                "status": status,
                "tags": tags,
                "updated_at": updated_at,
                "usage_count": usage_count,
                "version": version,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if added_by is not UNSET:
            field_dict["added_by"] = added_by
        if canva is not UNSET:
            field_dict["canva"] = canva
        if content_type is not UNSET:
            field_dict["content_type"] = content_type
        if created_by is not UNSET:
            field_dict["created_by"] = created_by
        if describing is not UNSET:
            field_dict["describing"] = describing
        if description is not UNSET:
            field_dict["description"] = description
        if duration_ms is not UNSET:
            field_dict["duration_ms"] = duration_ms
        if edits is not UNSET:
            field_dict["edits"] = edits
        if embeddable is not UNSET:
            field_dict["embeddable"] = embeddable
        if error is not UNSET:
            field_dict["error"] = error
        if font is not UNSET:
            field_dict["font"] = font
        if height is not UNSET:
            field_dict["height"] = height
        if origin is not UNSET:
            field_dict["origin"] = origin
        if original_name is not UNSET:
            field_dict["original_name"] = original_name
        if original_url is not UNSET:
            field_dict["original_url"] = original_url
        if size is not UNSET:
            field_dict["size"] = size
        if snapshot_url is not UNSET:
            field_dict["snapshot_url"] = snapshot_url
        if source_url is not UNSET:
            field_dict["source_url"] = source_url
        if template is not UNSET:
            field_dict["template"] = template
        if thumbnail_url is not UNSET:
            field_dict["thumbnail_url"] = thumbnail_url
        if url is not UNSET:
            field_dict["url"] = url
        if visible_text is not UNSET:
            field_dict["visible_text"] = visible_text
        if width is not UNSET:
            field_dict["width"] = width

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.canva_link import CanvaLink  # noqa: PLC0415
        from ..models.content_edits import ContentEdits  # noqa: PLC0415
        from ..models.design_output_body_component_latest import DesignOutputBodyComponentLatest  # noqa: PLC0415
        from ..models.font_info import FontInfo  # noqa: PLC0415
        from ..models.origin import Origin  # noqa: PLC0415
        from ..models.rendition import Rendition  # noqa: PLC0415
        from ..models.user import User  # noqa: PLC0415

        d = dict(src_dict)
        component_latest = DesignOutputBodyComponentLatest.from_dict(d.pop("component_latest"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        document = d.pop("document")

        document_version = d.pop("document_version")

        id = UUID(d.pop("id"))

        kind = DesignOutputBodyKind(d.pop("kind"))

        name = d.pop("name")

        organization_id = UUID(d.pop("organization_id"))

        def _parse_renditions(data: object) -> list[Rendition] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                renditions_type_0 = []
                _renditions_type_0 = data
                for renditions_type_0_item_data in _renditions_type_0:
                    renditions_type_0_item = Rendition.from_dict(renditions_type_0_item_data)

                    renditions_type_0.append(renditions_type_0_item)

                return renditions_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[Rendition] | None, data)

        renditions = _parse_renditions(d.pop("renditions"))

        searchable = d.pop("searchable")

        status = DesignOutputBodyStatus(d.pop("status"))

        def _parse_tags(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                tags_type_0 = cast(list[str], data)

                return tags_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        tags = _parse_tags(d.pop("tags"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        usage_count = d.pop("usage_count")

        version = d.pop("version")

        schema = d.pop("$schema", UNSET)

        _added_by = d.pop("added_by", UNSET)
        added_by: User | Unset
        if isinstance(_added_by, Unset):
            added_by = UNSET
        else:
            added_by = User.from_dict(_added_by)

        _canva = d.pop("canva", UNSET)
        canva: CanvaLink | Unset
        if isinstance(_canva, Unset):
            canva = UNSET
        else:
            canva = CanvaLink.from_dict(_canva)

        content_type = d.pop("content_type", UNSET)

        _created_by = d.pop("created_by", UNSET)
        created_by: UUID | Unset
        if isinstance(_created_by, Unset):
            created_by = UNSET
        else:
            created_by = UUID(_created_by)

        describing = d.pop("describing", UNSET)

        description = d.pop("description", UNSET)

        duration_ms = d.pop("duration_ms", UNSET)

        _edits = d.pop("edits", UNSET)
        edits: ContentEdits | Unset
        if isinstance(_edits, Unset):
            edits = UNSET
        else:
            edits = ContentEdits.from_dict(_edits)

        embeddable = d.pop("embeddable", UNSET)

        error = d.pop("error", UNSET)

        _font = d.pop("font", UNSET)
        font: FontInfo | Unset
        if isinstance(_font, Unset):
            font = UNSET
        else:
            font = FontInfo.from_dict(_font)

        height = d.pop("height", UNSET)

        _origin = d.pop("origin", UNSET)
        origin: Origin | Unset
        if isinstance(_origin, Unset):
            origin = UNSET
        else:
            origin = Origin.from_dict(_origin)

        original_name = d.pop("original_name", UNSET)

        original_url = d.pop("original_url", UNSET)

        size = d.pop("size", UNSET)

        snapshot_url = d.pop("snapshot_url", UNSET)

        source_url = d.pop("source_url", UNSET)

        template = d.pop("template", UNSET)

        thumbnail_url = d.pop("thumbnail_url", UNSET)

        url = d.pop("url", UNSET)

        visible_text = d.pop("visible_text", UNSET)

        width = d.pop("width", UNSET)

        design_output_body = cls(
            component_latest=component_latest,
            created_at=created_at,
            document=document,
            document_version=document_version,
            id=id,
            kind=kind,
            name=name,
            organization_id=organization_id,
            renditions=renditions,
            searchable=searchable,
            status=status,
            tags=tags,
            updated_at=updated_at,
            usage_count=usage_count,
            version=version,
            schema=schema,
            added_by=added_by,
            canva=canva,
            content_type=content_type,
            created_by=created_by,
            describing=describing,
            description=description,
            duration_ms=duration_ms,
            edits=edits,
            embeddable=embeddable,
            error=error,
            font=font,
            height=height,
            origin=origin,
            original_name=original_name,
            original_url=original_url,
            size=size,
            snapshot_url=snapshot_url,
            source_url=source_url,
            template=template,
            thumbnail_url=thumbnail_url,
            url=url,
            visible_text=visible_text,
            width=width,
        )

        return design_output_body
