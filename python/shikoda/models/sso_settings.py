from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.sso_connection_out import SSOConnectionOut
    from ..models.sso_domain_out import SSODomainOut


T = TypeVar("T", bound="SSOSettings")


@_attrs_define
class SSOSettings:
    """
    Attributes:
        callback_url (str):
        domains (list[SSODomainOut] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
        connection (SSOConnectionOut | Unset):
    """

    callback_url: str
    domains: list[SSODomainOut] | None
    schema: str | Unset = UNSET
    connection: SSOConnectionOut | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        callback_url = self.callback_url

        domains: list[dict[str, Any]] | None
        if isinstance(self.domains, list):
            domains = []
            for domains_type_0_item_data in self.domains:
                domains_type_0_item = domains_type_0_item_data.to_dict()
                domains.append(domains_type_0_item)

        else:
            domains = self.domains

        schema = self.schema

        connection: dict[str, Any] | Unset = UNSET
        if not isinstance(self.connection, Unset):
            connection = self.connection.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "callback_url": callback_url,
                "domains": domains,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if connection is not UNSET:
            field_dict["connection"] = connection

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.sso_connection_out import SSOConnectionOut  # noqa: PLC0415
        from ..models.sso_domain_out import SSODomainOut  # noqa: PLC0415

        d = dict(src_dict)
        callback_url = d.pop("callback_url")

        def _parse_domains(data: object) -> list[SSODomainOut] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                domains_type_0 = []
                _domains_type_0 = data
                for domains_type_0_item_data in _domains_type_0:
                    domains_type_0_item = SSODomainOut.from_dict(domains_type_0_item_data)

                    domains_type_0.append(domains_type_0_item)

                return domains_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[SSODomainOut] | None, data)

        domains = _parse_domains(d.pop("domains"))

        schema = d.pop("$schema", UNSET)

        _connection = d.pop("connection", UNSET)
        connection: SSOConnectionOut | Unset
        if isinstance(_connection, Unset):
            connection = UNSET
        else:
            connection = SSOConnectionOut.from_dict(_connection)

        sso_settings = cls(
            callback_url=callback_url,
            domains=domains,
            schema=schema,
            connection=connection,
        )

        return sso_settings
