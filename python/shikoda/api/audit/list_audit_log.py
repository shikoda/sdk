import datetime
from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.list_audit_output_body import ListAuditOutputBody
from ...types import UNSET, Response, Unset


def _get_kwargs(
    org: str,
    *,
    q: str | Unset = UNSET,
    action: list[str] | None | Unset = UNSET,
    actor: list[str] | None | Unset = UNSET,
    target_type: str | Unset = UNSET,
    target_id: str | Unset = UNSET,
    location: UUID | Unset = UNSET,
    since: datetime.datetime | Unset = UNSET,
    until: datetime.datetime | Unset = UNSET,
    page: int | Unset = 1,
    limit: int | Unset = 50,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["q"] = q

    json_action: list[str] | None | Unset
    if isinstance(action, Unset):
        json_action = UNSET
    elif isinstance(action, list):
        json_action = action

    else:
        json_action = action
    params["action"] = json_action

    json_actor: list[str] | None | Unset
    if isinstance(actor, Unset):
        json_actor = UNSET
    elif isinstance(actor, list):
        json_actor = actor

    else:
        json_actor = actor
    params["actor"] = json_actor

    params["target_type"] = target_type

    params["target_id"] = target_id

    json_location: str | Unset = UNSET
    if not isinstance(location, Unset):
        json_location = str(location)
    params["location"] = json_location

    json_since: str | Unset = UNSET
    if not isinstance(since, Unset):
        json_since = since.isoformat()
    params["since"] = json_since

    json_until: str | Unset = UNSET
    if not isinstance(until, Unset):
        json_until = until.isoformat()
    params["until"] = json_until

    params["page"] = page

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/organizations/{org}/audit-log".format(
            org=quote(str(org), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorModel | ListAuditOutputBody:
    if response.status_code == 200:
        response_200 = ListAuditOutputBody.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorModel | ListAuditOutputBody]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org: str,
    *,
    client: AuthenticatedClient,
    q: str | Unset = UNSET,
    action: list[str] | None | Unset = UNSET,
    actor: list[str] | None | Unset = UNSET,
    target_type: str | Unset = UNSET,
    target_id: str | Unset = UNSET,
    location: UUID | Unset = UNSET,
    since: datetime.datetime | Unset = UNSET,
    until: datetime.datetime | Unset = UNSET,
    page: int | Unset = 1,
    limit: int | Unset = 50,
) -> Response[ErrorModel | ListAuditOutputBody]:
    """The organization's audit log

     Every change, newest first, a page at a time, with filters. Needs audit.read.

    Args:
        org (str): The organization's id
        q (str | Unset): Words in the summary, the target's name or who did it
        action (list[str] | None | Unset): Only these actions (repeat, or comma-separate); a group
            prefix like screen. matches all of its actions
        actor (list[str] | None | Unset): Only by these people (user ids)
        target_type (str | Unset): Only about this kind of thing, e.g. screen
        target_id (str | Unset): Only about this one (with target_type)
        location (UUID | Unset): Only about this location (its screens and itself)
        since (datetime.datetime | Unset): From (RFC 3339)
        until (datetime.datetime | Unset): Before (RFC 3339)
        page (int | Unset):  Default: 1.
        limit (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | ListAuditOutputBody]
    """

    kwargs = _get_kwargs(
        org=org,
        q=q,
        action=action,
        actor=actor,
        target_type=target_type,
        target_id=target_id,
        location=location,
        since=since,
        until=until,
        page=page,
        limit=limit,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org: str,
    *,
    client: AuthenticatedClient,
    q: str | Unset = UNSET,
    action: list[str] | None | Unset = UNSET,
    actor: list[str] | None | Unset = UNSET,
    target_type: str | Unset = UNSET,
    target_id: str | Unset = UNSET,
    location: UUID | Unset = UNSET,
    since: datetime.datetime | Unset = UNSET,
    until: datetime.datetime | Unset = UNSET,
    page: int | Unset = 1,
    limit: int | Unset = 50,
) -> ErrorModel | ListAuditOutputBody | None:
    """The organization's audit log

     Every change, newest first, a page at a time, with filters. Needs audit.read.

    Args:
        org (str): The organization's id
        q (str | Unset): Words in the summary, the target's name or who did it
        action (list[str] | None | Unset): Only these actions (repeat, or comma-separate); a group
            prefix like screen. matches all of its actions
        actor (list[str] | None | Unset): Only by these people (user ids)
        target_type (str | Unset): Only about this kind of thing, e.g. screen
        target_id (str | Unset): Only about this one (with target_type)
        location (UUID | Unset): Only about this location (its screens and itself)
        since (datetime.datetime | Unset): From (RFC 3339)
        until (datetime.datetime | Unset): Before (RFC 3339)
        page (int | Unset):  Default: 1.
        limit (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | ListAuditOutputBody
    """

    return sync_detailed(
        org=org,
        client=client,
        q=q,
        action=action,
        actor=actor,
        target_type=target_type,
        target_id=target_id,
        location=location,
        since=since,
        until=until,
        page=page,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    org: str,
    *,
    client: AuthenticatedClient,
    q: str | Unset = UNSET,
    action: list[str] | None | Unset = UNSET,
    actor: list[str] | None | Unset = UNSET,
    target_type: str | Unset = UNSET,
    target_id: str | Unset = UNSET,
    location: UUID | Unset = UNSET,
    since: datetime.datetime | Unset = UNSET,
    until: datetime.datetime | Unset = UNSET,
    page: int | Unset = 1,
    limit: int | Unset = 50,
) -> Response[ErrorModel | ListAuditOutputBody]:
    """The organization's audit log

     Every change, newest first, a page at a time, with filters. Needs audit.read.

    Args:
        org (str): The organization's id
        q (str | Unset): Words in the summary, the target's name or who did it
        action (list[str] | None | Unset): Only these actions (repeat, or comma-separate); a group
            prefix like screen. matches all of its actions
        actor (list[str] | None | Unset): Only by these people (user ids)
        target_type (str | Unset): Only about this kind of thing, e.g. screen
        target_id (str | Unset): Only about this one (with target_type)
        location (UUID | Unset): Only about this location (its screens and itself)
        since (datetime.datetime | Unset): From (RFC 3339)
        until (datetime.datetime | Unset): Before (RFC 3339)
        page (int | Unset):  Default: 1.
        limit (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | ListAuditOutputBody]
    """

    kwargs = _get_kwargs(
        org=org,
        q=q,
        action=action,
        actor=actor,
        target_type=target_type,
        target_id=target_id,
        location=location,
        since=since,
        until=until,
        page=page,
        limit=limit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org: str,
    *,
    client: AuthenticatedClient,
    q: str | Unset = UNSET,
    action: list[str] | None | Unset = UNSET,
    actor: list[str] | None | Unset = UNSET,
    target_type: str | Unset = UNSET,
    target_id: str | Unset = UNSET,
    location: UUID | Unset = UNSET,
    since: datetime.datetime | Unset = UNSET,
    until: datetime.datetime | Unset = UNSET,
    page: int | Unset = 1,
    limit: int | Unset = 50,
) -> ErrorModel | ListAuditOutputBody | None:
    """The organization's audit log

     Every change, newest first, a page at a time, with filters. Needs audit.read.

    Args:
        org (str): The organization's id
        q (str | Unset): Words in the summary, the target's name or who did it
        action (list[str] | None | Unset): Only these actions (repeat, or comma-separate); a group
            prefix like screen. matches all of its actions
        actor (list[str] | None | Unset): Only by these people (user ids)
        target_type (str | Unset): Only about this kind of thing, e.g. screen
        target_id (str | Unset): Only about this one (with target_type)
        location (UUID | Unset): Only about this location (its screens and itself)
        since (datetime.datetime | Unset): From (RFC 3339)
        until (datetime.datetime | Unset): Before (RFC 3339)
        page (int | Unset):  Default: 1.
        limit (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | ListAuditOutputBody
    """

    return (
        await asyncio_detailed(
            org=org,
            client=client,
            q=q,
            action=action,
            actor=actor,
            target_type=target_type,
            target_id=target_id,
            location=location,
            since=since,
            until=until,
            page=page,
            limit=limit,
        )
    ).parsed
