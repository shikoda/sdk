from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.webhook_delivery import WebhookDelivery


T = TypeVar("T", bound="ListDeliveriesOutputBody")


@_attrs_define
class ListDeliveriesOutputBody:
    """
    Attributes:
        deliveries (list[WebhookDelivery] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    deliveries: list[WebhookDelivery] | None
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        deliveries: list[dict[str, Any]] | None
        if isinstance(self.deliveries, list):
            deliveries = []
            for deliveries_type_0_item_data in self.deliveries:
                deliveries_type_0_item = deliveries_type_0_item_data.to_dict()
                deliveries.append(deliveries_type_0_item)

        else:
            deliveries = self.deliveries

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "deliveries": deliveries,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.webhook_delivery import WebhookDelivery  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_deliveries(data: object) -> list[WebhookDelivery] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                deliveries_type_0 = []
                _deliveries_type_0 = data
                for deliveries_type_0_item_data in _deliveries_type_0:
                    deliveries_type_0_item = WebhookDelivery.from_dict(deliveries_type_0_item_data)

                    deliveries_type_0.append(deliveries_type_0_item)

                return deliveries_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[WebhookDelivery] | None, data)

        deliveries = _parse_deliveries(d.pop("deliveries"))

        schema = d.pop("$schema", UNSET)

        list_deliveries_output_body = cls(
            deliveries=deliveries,
            schema=schema,
        )

        return list_deliveries_output_body
