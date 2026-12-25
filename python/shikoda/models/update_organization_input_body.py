from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.update_organization_input_body_report_emails import UpdateOrganizationInputBodyReportEmails
from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateOrganizationInputBody")


@_attrs_define
class UpdateOrganizationInputBody:
    """
    Attributes:
        schema (str | Unset): A URL to the JSON Schema for this object.
        auto_update_end (str | Unset): HH:MM, excluded; before the start, it's the next day's (04:00 unless set). Never
            the same as the start (422)
        auto_update_players (bool | Unset): Players that can update themselves (Android) install new versions by
            themselves, between auto_update_start and auto_update_end
        auto_update_start (str | Unset): HH:MM in each screen's location time (03:00 unless set)
        contact_email (str | Unset): An email address
        contact_phone (str | Unset): Digits, spaces and + ( ) . / -
        deploy_approval (bool | Unset): Deployments by people without deployments.approve wherever they go wait for
            someone who has it (emergency alerts never wait). Turning it off leaves waiting ones waiting
        description (str | Unset):
        download_end (str | Unset): HH:MM, excluded; before the start, it's the next day's
        download_limit_mbps (int | Unset): Each player's download speed, Mbit/s; 0: no limit
        download_start (str | Unset): Players download new content only from this HH:MM to download_end, in each
            screen's location time; give both, or both "" for any time. Emergency alerts, maintenance, overrides and
            download_now deployments download at once
        name (str | Unset):
        report_emails (UpdateOrganizationInputBodyReportEmails | Unset): Email its insights to everyone who can see
            screens (each can turn it off): the week before each Monday, or the month before each 1st, at 07:00 in its first
            location's time
        require_two_factor (bool | Unset): Members must have two-step verification on to use the organization
        restart_days (list[int] | Unset): Players restart on these days (0 = Sunday) at restart_time, in each screen's
            location time, each screen within 10 minutes of it so a site doesn't restart at once: rebooting where they can,
            else restarting the app, else reloading. Not while an emergency alert shows, nor in a player's first 10 minutes;
            at most once a day. [] never (the default)
        restart_time (str | Unset): HH:MM (04:00 unless set)
        website (str | Unset): An http(s) address; https:// is added when it has no scheme
    """

    schema: str | Unset = UNSET
    auto_update_end: str | Unset = UNSET
    auto_update_players: bool | Unset = UNSET
    auto_update_start: str | Unset = UNSET
    contact_email: str | Unset = UNSET
    contact_phone: str | Unset = UNSET
    deploy_approval: bool | Unset = UNSET
    description: str | Unset = UNSET
    download_end: str | Unset = UNSET
    download_limit_mbps: int | Unset = UNSET
    download_start: str | Unset = UNSET
    name: str | Unset = UNSET
    report_emails: UpdateOrganizationInputBodyReportEmails | Unset = UNSET
    require_two_factor: bool | Unset = UNSET
    restart_days: list[int] | Unset = UNSET
    restart_time: str | Unset = UNSET
    website: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        schema = self.schema

        auto_update_end = self.auto_update_end

        auto_update_players = self.auto_update_players

        auto_update_start = self.auto_update_start

        contact_email = self.contact_email

        contact_phone = self.contact_phone

        deploy_approval = self.deploy_approval

        description = self.description

        download_end = self.download_end

        download_limit_mbps = self.download_limit_mbps

        download_start = self.download_start

        name = self.name

        report_emails: str | Unset = UNSET
        if not isinstance(self.report_emails, Unset):
            report_emails = self.report_emails.value

        require_two_factor = self.require_two_factor

        restart_days: list[int] | Unset = UNSET
        if not isinstance(self.restart_days, Unset):
            restart_days = self.restart_days

        restart_time = self.restart_time

        website = self.website

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if auto_update_end is not UNSET:
            field_dict["auto_update_end"] = auto_update_end
        if auto_update_players is not UNSET:
            field_dict["auto_update_players"] = auto_update_players
        if auto_update_start is not UNSET:
            field_dict["auto_update_start"] = auto_update_start
        if contact_email is not UNSET:
            field_dict["contact_email"] = contact_email
        if contact_phone is not UNSET:
            field_dict["contact_phone"] = contact_phone
        if deploy_approval is not UNSET:
            field_dict["deploy_approval"] = deploy_approval
        if description is not UNSET:
            field_dict["description"] = description
        if download_end is not UNSET:
            field_dict["download_end"] = download_end
        if download_limit_mbps is not UNSET:
            field_dict["download_limit_mbps"] = download_limit_mbps
        if download_start is not UNSET:
            field_dict["download_start"] = download_start
        if name is not UNSET:
            field_dict["name"] = name
        if report_emails is not UNSET:
            field_dict["report_emails"] = report_emails
        if require_two_factor is not UNSET:
            field_dict["require_two_factor"] = require_two_factor
        if restart_days is not UNSET:
            field_dict["restart_days"] = restart_days
        if restart_time is not UNSET:
            field_dict["restart_time"] = restart_time
        if website is not UNSET:
            field_dict["website"] = website

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        schema = d.pop("$schema", UNSET)

        auto_update_end = d.pop("auto_update_end", UNSET)

        auto_update_players = d.pop("auto_update_players", UNSET)

        auto_update_start = d.pop("auto_update_start", UNSET)

        contact_email = d.pop("contact_email", UNSET)

        contact_phone = d.pop("contact_phone", UNSET)

        deploy_approval = d.pop("deploy_approval", UNSET)

        description = d.pop("description", UNSET)

        download_end = d.pop("download_end", UNSET)

        download_limit_mbps = d.pop("download_limit_mbps", UNSET)

        download_start = d.pop("download_start", UNSET)

        name = d.pop("name", UNSET)

        _report_emails = d.pop("report_emails", UNSET)
        report_emails: UpdateOrganizationInputBodyReportEmails | Unset
        if isinstance(_report_emails, Unset):
            report_emails = UNSET
        else:
            report_emails = UpdateOrganizationInputBodyReportEmails(_report_emails)

        require_two_factor = d.pop("require_two_factor", UNSET)

        restart_days = cast(list[int], d.pop("restart_days", UNSET))

        restart_time = d.pop("restart_time", UNSET)

        website = d.pop("website", UNSET)

        update_organization_input_body = cls(
            schema=schema,
            auto_update_end=auto_update_end,
            auto_update_players=auto_update_players,
            auto_update_start=auto_update_start,
            contact_email=contact_email,
            contact_phone=contact_phone,
            deploy_approval=deploy_approval,
            description=description,
            download_end=download_end,
            download_limit_mbps=download_limit_mbps,
            download_start=download_start,
            name=name,
            report_emails=report_emails,
            require_two_factor=require_two_factor,
            restart_days=restart_days,
            restart_time=restart_time,
            website=website,
        )

        return update_organization_input_body
