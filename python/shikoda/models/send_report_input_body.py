from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.send_report_input_body_period import SendReportInputBodyPeriod
from ..types import UNSET, Unset

T = TypeVar("T", bound="SendReportInputBody")


@_attrs_define
class SendReportInputBody:
    """
    Attributes:
        period (SendReportInputBodyPeriod): The last whole week (Monday to Sunday) or month
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    period: SendReportInputBodyPeriod
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        period = self.period.value

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "period": period,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        period = SendReportInputBodyPeriod(d.pop("period"))

        schema = d.pop("$schema", UNSET)

        send_report_input_body = cls(
            period=period,
            schema=schema,
        )

        return send_report_input_body
