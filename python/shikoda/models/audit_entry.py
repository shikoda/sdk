from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.audit_actor import AuditActor
    from ..models.audit_entry_changes import AuditEntryChanges
    from ..models.audit_entry_details import AuditEntryDetails
    from ..models.audit_target import AuditTarget
    from ..models.location_ref import LocationRef


T = TypeVar("T", bound="AuditEntry")


@_attrs_define
class AuditEntry:
    """
    Attributes:
        action (str):
        action_name (str):
        created_at (datetime.datetime):
        group (str):
        id (UUID):
        summary (str): What happened, without who
        target (AuditTarget):
        actor (AuditActor | Unset):
        changes (AuditEntryChanges | Unset): field: {from, to}
        details (AuditEntryDetails | Unset):
        ip (str | Unset):
        location (LocationRef | Unset):
        user_agent (str | Unset):
        via (str | Unset): The connected app acting for them (e.g. Claude); empty in Shikoda itself
    """

    action: str
    action_name: str
    created_at: datetime.datetime
    group: str
    id: UUID
    summary: str
    target: AuditTarget
    actor: AuditActor | Unset = UNSET
    changes: AuditEntryChanges | Unset = UNSET
    details: AuditEntryDetails | Unset = UNSET
    ip: str | Unset = UNSET
    location: LocationRef | Unset = UNSET
    user_agent: str | Unset = UNSET
    via: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        action = self.action

        action_name = self.action_name

        created_at = self.created_at.isoformat()

        group = self.group

        id = str(self.id)

        summary = self.summary

        target = self.target.to_dict()

        actor: dict[str, Any] | Unset = UNSET
        if not isinstance(self.actor, Unset):
            actor = self.actor.to_dict()

        changes: dict[str, Any] | Unset = UNSET
        if not isinstance(self.changes, Unset):
            changes = self.changes.to_dict()

        details: dict[str, Any] | Unset = UNSET
        if not isinstance(self.details, Unset):
            details = self.details.to_dict()

        ip = self.ip

        location: dict[str, Any] | Unset = UNSET
        if not isinstance(self.location, Unset):
            location = self.location.to_dict()

        user_agent = self.user_agent

        via = self.via

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "action": action,
                "action_name": action_name,
                "created_at": created_at,
                "group": group,
                "id": id,
                "summary": summary,
                "target": target,
            }
        )
        if actor is not UNSET:
            field_dict["actor"] = actor
        if changes is not UNSET:
            field_dict["changes"] = changes
        if details is not UNSET:
            field_dict["details"] = details
        if ip is not UNSET:
            field_dict["ip"] = ip
        if location is not UNSET:
            field_dict["location"] = location
        if user_agent is not UNSET:
            field_dict["user_agent"] = user_agent
        if via is not UNSET:
            field_dict["via"] = via

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.audit_actor import AuditActor  # noqa: PLC0415
        from ..models.audit_entry_changes import AuditEntryChanges  # noqa: PLC0415
        from ..models.audit_entry_details import AuditEntryDetails  # noqa: PLC0415
        from ..models.audit_target import AuditTarget  # noqa: PLC0415
        from ..models.location_ref import LocationRef  # noqa: PLC0415

        d = dict(src_dict)
        action = d.pop("action")

        action_name = d.pop("action_name")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        group = d.pop("group")

        id = UUID(d.pop("id"))

        summary = d.pop("summary")

        target = AuditTarget.from_dict(d.pop("target"))

        _actor = d.pop("actor", UNSET)
        actor: AuditActor | Unset
        if isinstance(_actor, Unset):
            actor = UNSET
        else:
            actor = AuditActor.from_dict(_actor)

        _changes = d.pop("changes", UNSET)
        changes: AuditEntryChanges | Unset
        if isinstance(_changes, Unset):
            changes = UNSET
        else:
            changes = AuditEntryChanges.from_dict(_changes)

        _details = d.pop("details", UNSET)
        details: AuditEntryDetails | Unset
        if isinstance(_details, Unset):
            details = UNSET
        else:
            details = AuditEntryDetails.from_dict(_details)

        ip = d.pop("ip", UNSET)

        _location = d.pop("location", UNSET)
        location: LocationRef | Unset
        if isinstance(_location, Unset):
            location = UNSET
        else:
            location = LocationRef.from_dict(_location)

        user_agent = d.pop("user_agent", UNSET)

        via = d.pop("via", UNSET)

        audit_entry = cls(
            action=action,
            action_name=action_name,
            created_at=created_at,
            group=group,
            id=id,
            summary=summary,
            target=target,
            actor=actor,
            changes=changes,
            details=details,
            ip=ip,
            location=location,
            user_agent=user_agent,
            via=via,
        )

        return audit_entry
