from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.audit_staff import AuditStaff


T = TypeVar("T", bound="AuditActorCount")


@_attrs_define
class AuditActorCount:
    """
    Attributes:
        count (int):
        email (str | Unset):
        id (UUID | Unset): Absent for Shikoda itself
        name (str | Unset):
        staff (AuditStaff | Unset):
    """

    count: int
    email: str | Unset = UNSET
    id: UUID | Unset = UNSET
    name: str | Unset = UNSET
    staff: AuditStaff | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        count = self.count

        email = self.email

        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        name = self.name

        staff: dict[str, Any] | Unset = UNSET
        if not isinstance(self.staff, Unset):
            staff = self.staff.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "count": count,
            }
        )
        if email is not UNSET:
            field_dict["email"] = email
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if staff is not UNSET:
            field_dict["staff"] = staff

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.audit_staff import AuditStaff  # noqa: PLC0415

        d = dict(src_dict)
        count = d.pop("count")

        email = d.pop("email", UNSET)

        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id, Unset):
            id = UNSET
        else:
            id = UUID(_id)

        name = d.pop("name", UNSET)

        _staff = d.pop("staff", UNSET)
        staff: AuditStaff | Unset
        if isinstance(_staff, Unset):
            staff = UNSET
        else:
            staff = AuditStaff.from_dict(_staff)

        audit_actor_count = cls(
            count=count,
            email=email,
            id=id,
            name=name,
            staff=staff,
        )

        return audit_actor_count
