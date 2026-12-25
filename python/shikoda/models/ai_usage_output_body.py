from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ai_usage_output_body_partner_of import AIUsageOutputBodyPartnerOf
    from ..models.ai_usage_row import AIUsageRow
    from ..models.play_name import PlayName


T = TypeVar("T", bound="AIUsageOutputBody")


@_attrs_define
class AIUsageOutputBody:
    """
    Attributes:
        names (list[PlayName] | None):
        rows (list[AIUsageRow] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
        partner_of (AIUsageOutputBodyPartnerOf | Unset): Staff, by organization: each organization's partner id (absent:
            Shikoda's own)
        partners (list[PlayName] | None | Unset): Staff, by organization: every partner in scope, by name
    """

    names: list[PlayName] | None
    rows: list[AIUsageRow] | None
    schema: str | Unset = UNSET
    partner_of: AIUsageOutputBodyPartnerOf | Unset = UNSET
    partners: list[PlayName] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        names: list[dict[str, Any]] | None
        if isinstance(self.names, list):
            names = []
            for names_type_0_item_data in self.names:
                names_type_0_item = names_type_0_item_data.to_dict()
                names.append(names_type_0_item)

        else:
            names = self.names

        rows: list[dict[str, Any]] | None
        if isinstance(self.rows, list):
            rows = []
            for rows_type_0_item_data in self.rows:
                rows_type_0_item = rows_type_0_item_data.to_dict()
                rows.append(rows_type_0_item)

        else:
            rows = self.rows

        schema = self.schema

        partner_of: dict[str, Any] | Unset = UNSET
        if not isinstance(self.partner_of, Unset):
            partner_of = self.partner_of.to_dict()

        partners: list[dict[str, Any]] | None | Unset
        if isinstance(self.partners, Unset):
            partners = UNSET
        elif isinstance(self.partners, list):
            partners = []
            for partners_type_0_item_data in self.partners:
                partners_type_0_item = partners_type_0_item_data.to_dict()
                partners.append(partners_type_0_item)

        else:
            partners = self.partners

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "names": names,
                "rows": rows,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if partner_of is not UNSET:
            field_dict["partner_of"] = partner_of
        if partners is not UNSET:
            field_dict["partners"] = partners

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ai_usage_output_body_partner_of import AIUsageOutputBodyPartnerOf  # noqa: PLC0415
        from ..models.ai_usage_row import AIUsageRow  # noqa: PLC0415
        from ..models.play_name import PlayName  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_names(data: object) -> list[PlayName] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                names_type_0 = []
                _names_type_0 = data
                for names_type_0_item_data in _names_type_0:
                    names_type_0_item = PlayName.from_dict(names_type_0_item_data)

                    names_type_0.append(names_type_0_item)

                return names_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[PlayName] | None, data)

        names = _parse_names(d.pop("names"))

        def _parse_rows(data: object) -> list[AIUsageRow] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                rows_type_0 = []
                _rows_type_0 = data
                for rows_type_0_item_data in _rows_type_0:
                    rows_type_0_item = AIUsageRow.from_dict(rows_type_0_item_data)

                    rows_type_0.append(rows_type_0_item)

                return rows_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[AIUsageRow] | None, data)

        rows = _parse_rows(d.pop("rows"))

        schema = d.pop("$schema", UNSET)

        _partner_of = d.pop("partner_of", UNSET)
        partner_of: AIUsageOutputBodyPartnerOf | Unset
        if isinstance(_partner_of, Unset):
            partner_of = UNSET
        else:
            partner_of = AIUsageOutputBodyPartnerOf.from_dict(_partner_of)

        def _parse_partners(data: object) -> list[PlayName] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                partners_type_0 = []
                _partners_type_0 = data
                for partners_type_0_item_data in _partners_type_0:
                    partners_type_0_item = PlayName.from_dict(partners_type_0_item_data)

                    partners_type_0.append(partners_type_0_item)

                return partners_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[PlayName] | None | Unset, data)

        partners = _parse_partners(d.pop("partners", UNSET))

        ai_usage_output_body = cls(
            names=names,
            rows=rows,
            schema=schema,
            partner_of=partner_of,
            partners=partners,
        )

        return ai_usage_output_body
