from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..models.organization_report_emails import OrganizationReportEmails
from ..models.organization_role import OrganizationRole
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.org_partner import OrgPartner


T = TypeVar("T", bound="Organization")


@_attrs_define
class Organization:
    """
    Attributes:
        ads (bool): Paid ads (ad breaks, venue details) are offered to it; staff turn them on
        auto_update_end (str):
        auto_update_players (bool):
        auto_update_start (str):
        contact_email (str):
        contact_phone (str):
        created_at (datetime.datetime):
        deploy_approval (bool): Deployments by people who can't approve deployments everywhere they go wait for approval
        description (str): A short description, up to 300 characters
        download_end (str):
        download_limit_mbps (int): Each player's download speed, Mbit/s; 0: no limit
        download_start (str):
        id (UUID):
        integrations (list[str] | None): The integrations it has on (keys, e.g. stock-images)
        location_count (int): Locations the caller can see
        name (str):
        owner_id (UUID):
        permissions (list[str] | None): Held everywhere or at some locations; see list-permissions
        report_emails (OrganizationReportEmails):
        require_two_factor (bool):
        restart_days (list[int] | None): Its players restart on these days (0 = Sunday; [] never) at restart_time, HH:MM
            in each screen's location time
        restart_time (str):
        role (OrganizationRole):
        role_name (str): How people see the role, e.g. a custom role's name
        screen_count (int): Screens the caller can see that aren't revoked
        updated_at (datetime.datetime):
        website (str): An http(s) address
        schema (str | Unset): A URL to the JSON Schema for this object.
        partner (OrgPartner | Unset):
        picture_url (str | Unset): Its square picture (PNG); none shows its initial
    """

    ads: bool
    auto_update_end: str
    auto_update_players: bool
    auto_update_start: str
    contact_email: str
    contact_phone: str
    created_at: datetime.datetime
    deploy_approval: bool
    description: str
    download_end: str
    download_limit_mbps: int
    download_start: str
    id: UUID
    integrations: list[str] | None
    location_count: int
    name: str
    owner_id: UUID
    permissions: list[str] | None
    report_emails: OrganizationReportEmails
    require_two_factor: bool
    restart_days: list[int] | None
    restart_time: str
    role: OrganizationRole
    role_name: str
    screen_count: int
    updated_at: datetime.datetime
    website: str
    schema: str | Unset = UNSET
    partner: OrgPartner | Unset = UNSET
    picture_url: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        ads = self.ads

        auto_update_end = self.auto_update_end

        auto_update_players = self.auto_update_players

        auto_update_start = self.auto_update_start

        contact_email = self.contact_email

        contact_phone = self.contact_phone

        created_at = self.created_at.isoformat()

        deploy_approval = self.deploy_approval

        description = self.description

        download_end = self.download_end

        download_limit_mbps = self.download_limit_mbps

        download_start = self.download_start

        id = str(self.id)

        integrations: list[str] | None
        if isinstance(self.integrations, list):
            integrations = self.integrations

        else:
            integrations = self.integrations

        location_count = self.location_count

        name = self.name

        owner_id = str(self.owner_id)

        permissions: list[str] | None
        if isinstance(self.permissions, list):
            permissions = self.permissions

        else:
            permissions = self.permissions

        report_emails = self.report_emails.value

        require_two_factor = self.require_two_factor

        restart_days: list[int] | None
        if isinstance(self.restart_days, list):
            restart_days = self.restart_days

        else:
            restart_days = self.restart_days

        restart_time = self.restart_time

        role = self.role.value

        role_name = self.role_name

        screen_count = self.screen_count

        updated_at = self.updated_at.isoformat()

        website = self.website

        schema = self.schema

        partner: dict[str, Any] | Unset = UNSET
        if not isinstance(self.partner, Unset):
            partner = self.partner.to_dict()

        picture_url = self.picture_url

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "ads": ads,
                "auto_update_end": auto_update_end,
                "auto_update_players": auto_update_players,
                "auto_update_start": auto_update_start,
                "contact_email": contact_email,
                "contact_phone": contact_phone,
                "created_at": created_at,
                "deploy_approval": deploy_approval,
                "description": description,
                "download_end": download_end,
                "download_limit_mbps": download_limit_mbps,
                "download_start": download_start,
                "id": id,
                "integrations": integrations,
                "location_count": location_count,
                "name": name,
                "owner_id": owner_id,
                "permissions": permissions,
                "report_emails": report_emails,
                "require_two_factor": require_two_factor,
                "restart_days": restart_days,
                "restart_time": restart_time,
                "role": role,
                "role_name": role_name,
                "screen_count": screen_count,
                "updated_at": updated_at,
                "website": website,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if partner is not UNSET:
            field_dict["partner"] = partner
        if picture_url is not UNSET:
            field_dict["picture_url"] = picture_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.org_partner import OrgPartner  # noqa: PLC0415

        d = dict(src_dict)
        ads = d.pop("ads")

        auto_update_end = d.pop("auto_update_end")

        auto_update_players = d.pop("auto_update_players")

        auto_update_start = d.pop("auto_update_start")

        contact_email = d.pop("contact_email")

        contact_phone = d.pop("contact_phone")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        deploy_approval = d.pop("deploy_approval")

        description = d.pop("description")

        download_end = d.pop("download_end")

        download_limit_mbps = d.pop("download_limit_mbps")

        download_start = d.pop("download_start")

        id = UUID(d.pop("id"))

        def _parse_integrations(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                integrations_type_0 = cast(list[str], data)

                return integrations_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        integrations = _parse_integrations(d.pop("integrations"))

        location_count = d.pop("location_count")

        name = d.pop("name")

        owner_id = UUID(d.pop("owner_id"))

        def _parse_permissions(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                permissions_type_0 = cast(list[str], data)

                return permissions_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        permissions = _parse_permissions(d.pop("permissions"))

        report_emails = OrganizationReportEmails(d.pop("report_emails"))

        require_two_factor = d.pop("require_two_factor")

        def _parse_restart_days(data: object) -> list[int] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                restart_days_type_0 = cast(list[int], data)

                return restart_days_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int] | None, data)

        restart_days = _parse_restart_days(d.pop("restart_days"))

        restart_time = d.pop("restart_time")

        role = OrganizationRole(d.pop("role"))

        role_name = d.pop("role_name")

        screen_count = d.pop("screen_count")

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        website = d.pop("website")

        schema = d.pop("$schema", UNSET)

        _partner = d.pop("partner", UNSET)
        partner: OrgPartner | Unset
        if isinstance(_partner, Unset):
            partner = UNSET
        else:
            partner = OrgPartner.from_dict(_partner)

        picture_url = d.pop("picture_url", UNSET)

        organization = cls(
            ads=ads,
            auto_update_end=auto_update_end,
            auto_update_players=auto_update_players,
            auto_update_start=auto_update_start,
            contact_email=contact_email,
            contact_phone=contact_phone,
            created_at=created_at,
            deploy_approval=deploy_approval,
            description=description,
            download_end=download_end,
            download_limit_mbps=download_limit_mbps,
            download_start=download_start,
            id=id,
            integrations=integrations,
            location_count=location_count,
            name=name,
            owner_id=owner_id,
            permissions=permissions,
            report_emails=report_emails,
            require_two_factor=require_two_factor,
            restart_days=restart_days,
            restart_time=restart_time,
            role=role,
            role_name=role_name,
            screen_count=screen_count,
            updated_at=updated_at,
            website=website,
            schema=schema,
            partner=partner,
            picture_url=picture_url,
        )

        return organization
