import datetime
from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.delivery import Delivery
from ...models.error_model import ErrorModel
from ...types import UNSET, Response, Unset


def _get_kwargs(
    org: str,
    *,
    from_: datetime.datetime,
    to: datetime.datetime,
    location_id: UUID | Unset = UNSET,
    screen_id: str | Unset = UNSET,
    deployment_id: UUID | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_from_ = from_.isoformat()
    params["from"] = json_from_

    json_to = to.isoformat()
    params["to"] = json_to

    json_location_id: str | Unset = UNSET
    if not isinstance(location_id, Unset):
        json_location_id = str(location_id)
    params["location_id"] = json_location_id

    params["screen_id"] = screen_id

    json_deployment_id: str | Unset = UNSET
    if not isinstance(deployment_id, Unset):
        json_deployment_id = str(deployment_id)
    params["deployment_id"] = json_deployment_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/organizations/{org}/delivery".format(
            org=quote(str(org), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Delivery | ErrorModel:
    if response.status_code == 200:
        response_200 = Delivery.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Delivery | ErrorModel]:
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
    from_: datetime.datetime,
    to: datetime.datetime,
    location_id: UUID | Unset = UNSET,
    screen_id: str | Unset = UNSET,
    deployment_id: UUID | Unset = UNSET,
) -> Response[Delivery | ErrorModel]:
    """Planned vs played

     For the screens you can see: the minutes each deployment should have been on screen (by the same
    rule as planning, noted every minute for paired screens) and what became of them: played (the screen
    said it showed it, display not off), offline (its player sent nothing), display_off, or other (it
    showed something else: still downloading, or a player that can't play it). Minutes before a screen's
    first sample and the last 5 minutes don't count. `since` is when noting began. With deployment_id,
    that deployment's screens too. Everyone who can see screens.

    Args:
        org (str): The organization's id
        from_ (datetime.datetime): From (RFC 3339)
        to (datetime.datetime): Before (RFC 3339)
        location_id (UUID | Unset): Only screens at this location
        screen_id (str | Unset): Only this screen
        deployment_id (UUID | Unset): Only this deployment, with its screens

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Delivery | ErrorModel]
    """

    kwargs = _get_kwargs(
        org=org,
        from_=from_,
        to=to,
        location_id=location_id,
        screen_id=screen_id,
        deployment_id=deployment_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org: str,
    *,
    client: AuthenticatedClient,
    from_: datetime.datetime,
    to: datetime.datetime,
    location_id: UUID | Unset = UNSET,
    screen_id: str | Unset = UNSET,
    deployment_id: UUID | Unset = UNSET,
) -> Delivery | ErrorModel | None:
    """Planned vs played

     For the screens you can see: the minutes each deployment should have been on screen (by the same
    rule as planning, noted every minute for paired screens) and what became of them: played (the screen
    said it showed it, display not off), offline (its player sent nothing), display_off, or other (it
    showed something else: still downloading, or a player that can't play it). Minutes before a screen's
    first sample and the last 5 minutes don't count. `since` is when noting began. With deployment_id,
    that deployment's screens too. Everyone who can see screens.

    Args:
        org (str): The organization's id
        from_ (datetime.datetime): From (RFC 3339)
        to (datetime.datetime): Before (RFC 3339)
        location_id (UUID | Unset): Only screens at this location
        screen_id (str | Unset): Only this screen
        deployment_id (UUID | Unset): Only this deployment, with its screens

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Delivery | ErrorModel
    """

    return sync_detailed(
        org=org,
        client=client,
        from_=from_,
        to=to,
        location_id=location_id,
        screen_id=screen_id,
        deployment_id=deployment_id,
    ).parsed


async def asyncio_detailed(
    org: str,
    *,
    client: AuthenticatedClient,
    from_: datetime.datetime,
    to: datetime.datetime,
    location_id: UUID | Unset = UNSET,
    screen_id: str | Unset = UNSET,
    deployment_id: UUID | Unset = UNSET,
) -> Response[Delivery | ErrorModel]:
    """Planned vs played

     For the screens you can see: the minutes each deployment should have been on screen (by the same
    rule as planning, noted every minute for paired screens) and what became of them: played (the screen
    said it showed it, display not off), offline (its player sent nothing), display_off, or other (it
    showed something else: still downloading, or a player that can't play it). Minutes before a screen's
    first sample and the last 5 minutes don't count. `since` is when noting began. With deployment_id,
    that deployment's screens too. Everyone who can see screens.

    Args:
        org (str): The organization's id
        from_ (datetime.datetime): From (RFC 3339)
        to (datetime.datetime): Before (RFC 3339)
        location_id (UUID | Unset): Only screens at this location
        screen_id (str | Unset): Only this screen
        deployment_id (UUID | Unset): Only this deployment, with its screens

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Delivery | ErrorModel]
    """

    kwargs = _get_kwargs(
        org=org,
        from_=from_,
        to=to,
        location_id=location_id,
        screen_id=screen_id,
        deployment_id=deployment_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org: str,
    *,
    client: AuthenticatedClient,
    from_: datetime.datetime,
    to: datetime.datetime,
    location_id: UUID | Unset = UNSET,
    screen_id: str | Unset = UNSET,
    deployment_id: UUID | Unset = UNSET,
) -> Delivery | ErrorModel | None:
    """Planned vs played

     For the screens you can see: the minutes each deployment should have been on screen (by the same
    rule as planning, noted every minute for paired screens) and what became of them: played (the screen
    said it showed it, display not off), offline (its player sent nothing), display_off, or other (it
    showed something else: still downloading, or a player that can't play it). Minutes before a screen's
    first sample and the last 5 minutes don't count. `since` is when noting began. With deployment_id,
    that deployment's screens too. Everyone who can see screens.

    Args:
        org (str): The organization's id
        from_ (datetime.datetime): From (RFC 3339)
        to (datetime.datetime): Before (RFC 3339)
        location_id (UUID | Unset): Only screens at this location
        screen_id (str | Unset): Only this screen
        deployment_id (UUID | Unset): Only this deployment, with its screens

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Delivery | ErrorModel
    """

    return (
        await asyncio_detailed(
            org=org,
            client=client,
            from_=from_,
            to=to,
            location_id=location_id,
            screen_id=screen_id,
            deployment_id=deployment_id,
        )
    ).parsed
