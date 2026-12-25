from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.delivery_deployment import DeliveryDeployment
    from ..models.delivery_screen import DeliveryScreen
    from ..models.delivery_sum import DeliverySum


T = TypeVar("T", bound="Delivery")


@_attrs_define
class Delivery:
    """
    Attributes:
        deployments (list[DeliveryDeployment] | None): Most planned first
        screens (list[DeliveryScreen] | None): With deployment: its screens, least played first; else empty
        total (DeliverySum):
        schema (str | Unset): A URL to the JSON Schema for this object.
        since (datetime.datetime | Unset): The first minute noted for the organization: nothing before it is known
    """

    deployments: list[DeliveryDeployment] | None
    screens: list[DeliveryScreen] | None
    total: DeliverySum
    schema: str | Unset = UNSET
    since: datetime.datetime | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        deployments: list[dict[str, Any]] | None
        if isinstance(self.deployments, list):
            deployments = []
            for deployments_type_0_item_data in self.deployments:
                deployments_type_0_item = deployments_type_0_item_data.to_dict()
                deployments.append(deployments_type_0_item)

        else:
            deployments = self.deployments

        screens: list[dict[str, Any]] | None
        if isinstance(self.screens, list):
            screens = []
            for screens_type_0_item_data in self.screens:
                screens_type_0_item = screens_type_0_item_data.to_dict()
                screens.append(screens_type_0_item)

        else:
            screens = self.screens

        total = self.total.to_dict()

        schema = self.schema

        since: str | Unset = UNSET
        if not isinstance(self.since, Unset):
            since = self.since.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "deployments": deployments,
                "screens": screens,
                "total": total,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if since is not UNSET:
            field_dict["since"] = since

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.delivery_deployment import DeliveryDeployment  # noqa: PLC0415
        from ..models.delivery_screen import DeliveryScreen  # noqa: PLC0415
        from ..models.delivery_sum import DeliverySum  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_deployments(data: object) -> list[DeliveryDeployment] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                deployments_type_0 = []
                _deployments_type_0 = data
                for deployments_type_0_item_data in _deployments_type_0:
                    deployments_type_0_item = DeliveryDeployment.from_dict(deployments_type_0_item_data)

                    deployments_type_0.append(deployments_type_0_item)

                return deployments_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[DeliveryDeployment] | None, data)

        deployments = _parse_deployments(d.pop("deployments"))

        def _parse_screens(data: object) -> list[DeliveryScreen] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                screens_type_0 = []
                _screens_type_0 = data
                for screens_type_0_item_data in _screens_type_0:
                    screens_type_0_item = DeliveryScreen.from_dict(screens_type_0_item_data)

                    screens_type_0.append(screens_type_0_item)

                return screens_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[DeliveryScreen] | None, data)

        screens = _parse_screens(d.pop("screens"))

        total = DeliverySum.from_dict(d.pop("total"))

        schema = d.pop("$schema", UNSET)

        _since = d.pop("since", UNSET)
        since: datetime.datetime | Unset
        if isinstance(_since, Unset):
            since = UNSET
        else:
            since = datetime.datetime.fromisoformat(_since)

        delivery = cls(
            deployments=deployments,
            screens=screens,
            total=total,
            schema=schema,
            since=since,
        )

        return delivery
