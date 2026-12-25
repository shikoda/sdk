from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.schedule_version_summary import ScheduleVersionSummary


T = TypeVar("T", bound="ScheduleVersionsOutputBody")


@_attrs_define
class ScheduleVersionsOutputBody:
    """
    Attributes:
        versions (list[ScheduleVersionSummary] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    versions: list[ScheduleVersionSummary] | None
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
        from ..models.schedule_version_summary import ScheduleVersionSummary  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_versions(data: object) -> list[ScheduleVersionSummary] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                versions_type_0 = []
                _versions_type_0 = data
                for versions_type_0_item_data in _versions_type_0:
                    versions_type_0_item = ScheduleVersionSummary.from_dict(versions_type_0_item_data)

                    versions_type_0.append(versions_type_0_item)

                return versions_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ScheduleVersionSummary] | None, data)

        versions = _parse_versions(d.pop("versions"))

        schema = d.pop("$schema", UNSET)

        schedule_versions_output_body = cls(
            versions=versions,
            schema=schema,
        )

        return schedule_versions_output_body
