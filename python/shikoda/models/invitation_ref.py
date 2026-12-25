from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.invitation_ref_status import InvitationRefStatus

T = TypeVar("T", bound="InvitationRef")


@_attrs_define
class InvitationRef:
    """
    Attributes:
        email (str):
        id (UUID):
        status (InvitationRefStatus):
    """

    email: str
    id: UUID
    status: InvitationRefStatus

    def to_dict(self) -> dict[str, Any]:
        email = self.email

        id = str(self.id)

        status = self.status.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "email": email,
                "id": id,
                "status": status,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        email = d.pop("email")

        id = UUID(d.pop("id"))

        status = InvitationRefStatus(d.pop("status"))

        invitation_ref = cls(
            email=email,
            id=id,
            status=status,
        )

        return invitation_ref
