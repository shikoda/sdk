from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.playlist_version_summary import PlaylistVersionSummary


T = TypeVar("T", bound="PlaylistVersionsOutputBody")


@_attrs_define
class PlaylistVersionsOutputBody:
    """
    Attributes:
        versions (list[PlaylistVersionSummary] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    versions: list[PlaylistVersionSummary] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        versions: list[dict[str, Any]] | None
        if isinstance(self.versions, list):
            versions = []
            for versions_type_0_item_data in self.versions:
                versions_type_0_item = versions_type_0_item_data.to_dict()
                versions.append(versions_type_0_item)

        else:
            versions = self.versions

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "versions": versions,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.playlist_version_summary import PlaylistVersionSummary  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_versions(data: object) -> list[PlaylistVersionSummary] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                versions_type_0 = []
                _versions_type_0 = data
                for versions_type_0_item_data in _versions_type_0:
                    versions_type_0_item = PlaylistVersionSummary.from_dict(versions_type_0_item_data)

                    versions_type_0.append(versions_type_0_item)

                return versions_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[PlaylistVersionSummary] | None, data)

        versions = _parse_versions(d.pop("versions"))

        schema = d.pop("$schema", UNSET)

        playlist_versions_output_body = cls(
            versions=versions,
            schema=schema,
        )

        return playlist_versions_output_body
