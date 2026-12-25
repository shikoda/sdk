from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.notification_type import NotificationType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.content_ref import ContentRef
    from ..models.data_source_ref import DataSourceRef
    from ..models.hub_ref import HubRef
    from ..models.invitation_ref import InvitationRef
    from ..models.notice_deployment import NoticeDeployment
    from ..models.organization_ref import OrganizationRef
    from ..models.screen_ref import ScreenRef
    from ..models.user import User
    from ..models.webhook_ref import WebhookRef


T = TypeVar("T", bound="Notification")


@_attrs_define
class Notification:
    """
    Attributes:
        created_at (datetime.datetime):
        id (UUID):
        read (bool):
        type_ (NotificationType): New types may be added: show unknown ones generically
        actor (User | Unset):
        content (ContentRef | Unset):
        data_source (DataSourceRef | Unset):
        deployment (NoticeDeployment | Unset):
        hub (HubRef | Unset):
        invitation (InvitationRef | Unset):
        organization (OrganizationRef | Unset):
        screen (ScreenRef | Unset):
        webhook (WebhookRef | Unset):
    """

    created_at: datetime.datetime
    id: UUID
    read: bool
    type_: NotificationType
    actor: User | Unset = UNSET
    content: ContentRef | Unset = UNSET
    data_source: DataSourceRef | Unset = UNSET
    deployment: NoticeDeployment | Unset = UNSET
    hub: HubRef | Unset = UNSET
    invitation: InvitationRef | Unset = UNSET
    organization: OrganizationRef | Unset = UNSET
    screen: ScreenRef | Unset = UNSET
    webhook: WebhookRef | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        created_at = self.created_at.isoformat()

        id = str(self.id)

        read = self.read

        type_ = self.type_.value

        actor: dict[str, Any] | Unset = UNSET
        if not isinstance(self.actor, Unset):
            actor = self.actor.to_dict()

        content: dict[str, Any] | Unset = UNSET
        if not isinstance(self.content, Unset):
            content = self.content.to_dict()

        data_source: dict[str, Any] | Unset = UNSET
        if not isinstance(self.data_source, Unset):
            data_source = self.data_source.to_dict()

        deployment: dict[str, Any] | Unset = UNSET
        if not isinstance(self.deployment, Unset):
            deployment = self.deployment.to_dict()

        hub: dict[str, Any] | Unset = UNSET
        if not isinstance(self.hub, Unset):
            hub = self.hub.to_dict()

        invitation: dict[str, Any] | Unset = UNSET
        if not isinstance(self.invitation, Unset):
            invitation = self.invitation.to_dict()

        organization: dict[str, Any] | Unset = UNSET
        if not isinstance(self.organization, Unset):
            organization = self.organization.to_dict()

        screen: dict[str, Any] | Unset = UNSET
        if not isinstance(self.screen, Unset):
            screen = self.screen.to_dict()

        webhook: dict[str, Any] | Unset = UNSET
        if not isinstance(self.webhook, Unset):
            webhook = self.webhook.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "created_at": created_at,
                "id": id,
                "read": read,
                "type": type_,
            }
        )
        if actor is not UNSET:
            field_dict["actor"] = actor
        if content is not UNSET:
            field_dict["content"] = content
        if data_source is not UNSET:
            field_dict["data_source"] = data_source
        if deployment is not UNSET:
            field_dict["deployment"] = deployment
        if hub is not UNSET:
            field_dict["hub"] = hub
        if invitation is not UNSET:
            field_dict["invitation"] = invitation
        if organization is not UNSET:
            field_dict["organization"] = organization
        if screen is not UNSET:
            field_dict["screen"] = screen
        if webhook is not UNSET:
            field_dict["webhook"] = webhook

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.content_ref import ContentRef  # noqa: PLC0415
        from ..models.data_source_ref import DataSourceRef  # noqa: PLC0415
        from ..models.hub_ref import HubRef  # noqa: PLC0415
        from ..models.invitation_ref import InvitationRef  # noqa: PLC0415
        from ..models.notice_deployment import NoticeDeployment  # noqa: PLC0415
        from ..models.organization_ref import OrganizationRef  # noqa: PLC0415
        from ..models.screen_ref import ScreenRef  # noqa: PLC0415
        from ..models.user import User  # noqa: PLC0415
        from ..models.webhook_ref import WebhookRef  # noqa: PLC0415

        d = dict(src_dict)
        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        id = UUID(d.pop("id"))

        read = d.pop("read")

        type_ = NotificationType(d.pop("type"))

        _actor = d.pop("actor", UNSET)
        actor: User | Unset
        if isinstance(_actor, Unset):
            actor = UNSET
        else:
            actor = User.from_dict(_actor)

        _content = d.pop("content", UNSET)
        content: ContentRef | Unset
        if isinstance(_content, Unset):
            content = UNSET
        else:
            content = ContentRef.from_dict(_content)

        _data_source = d.pop("data_source", UNSET)
        data_source: DataSourceRef | Unset
        if isinstance(_data_source, Unset):
            data_source = UNSET
        else:
            data_source = DataSourceRef.from_dict(_data_source)

        _deployment = d.pop("deployment", UNSET)
        deployment: NoticeDeployment | Unset
        if isinstance(_deployment, Unset):
            deployment = UNSET
        else:
            deployment = NoticeDeployment.from_dict(_deployment)

        _hub = d.pop("hub", UNSET)
        hub: HubRef | Unset
        if isinstance(_hub, Unset):
            hub = UNSET
        else:
            hub = HubRef.from_dict(_hub)

        _invitation = d.pop("invitation", UNSET)
        invitation: InvitationRef | Unset
        if isinstance(_invitation, Unset):
            invitation = UNSET
        else:
            invitation = InvitationRef.from_dict(_invitation)

        _organization = d.pop("organization", UNSET)
        organization: OrganizationRef | Unset
        if isinstance(_organization, Unset):
            organization = UNSET
        else:
            organization = OrganizationRef.from_dict(_organization)

        _screen = d.pop("screen", UNSET)
        screen: ScreenRef | Unset
        if isinstance(_screen, Unset):
            screen = UNSET
        else:
            screen = ScreenRef.from_dict(_screen)

        _webhook = d.pop("webhook", UNSET)
        webhook: WebhookRef | Unset
        if isinstance(_webhook, Unset):
            webhook = UNSET
        else:
            webhook = WebhookRef.from_dict(_webhook)

        notification = cls(
            created_at=created_at,
            id=id,
            read=read,
            type_=type_,
            actor=actor,
            content=content,
            data_source=data_source,
            deployment=deployment,
            hub=hub,
            invitation=invitation,
            organization=organization,
            screen=screen,
            webhook=webhook,
        )

        return notification
