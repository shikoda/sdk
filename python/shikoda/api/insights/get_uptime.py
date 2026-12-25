import datetime
from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.uptime import Uptime
from ...types import UNSET, Response, Unset


def _get_kwargs(
    org: str,
    *,
    from_: datetime.datetime,
    to: datetime.datetime,
    tz: str | Unset = "UTC",
    location_id: UUID | Unset = UNSET,
    screen_id: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_from_ = from_.isoformat()
    params["from"] = json_from_

    json_to = to.isoformat()
    params["to"] = json_to

    params["tz"] = tz

    json_location_id: str | Unset = UNSET
    if not isinstance(location_id, Unset):
        json_location_id = str(location_id)
    params["location_id"] = json_location_id

    params["screen_id"] = screen_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/organizations/{org}/uptime".format(
            org=quote(str(org), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> ErrorModel | Uptime:
    if response.status_code == 200:
        response_200 = Uptime.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorModel | Uptime]:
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
    tz: str | Unset = "UTC",
    location_id: UUID | Unset = UNSET,
    screen_id: str | Unset = UNSET,
) -> Response[ErrorModel | Uptime]:
    """How much of the time screens were up

     For the screens you can see: the minutes their player was running (it samples every minute) out of
    the minutes it could have, from its first report on, so a screen paired during the period isn't
    counted down before. Screens whose player hasn't reported (older players) have `reporting` false.
    Also the minutes the display was on or off, where the player can tell, and the same added up by
    location, by day (in `tz`) and in total. The last 5 minutes don't count: players send their samples
    every minute. Everyone who can see screens.

    Args:
        org (str): The organization's id
        from_ (datetime.datetime): From (RFC 3339)
        to (datetime.datetime): Before (RFC 3339)
        tz (str | Unset): IANA time zone for days, e.g. Europe/Lisbon Default: 'UTC'.
        location_id (UUID | Unset): Only screens at this location
        screen_id (str | Unset): Only this screen

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | Uptime]
    """

    kwargs = _get_kwargs(
        org=org,
        from_=from_,
        to=to,
        tz=tz,
        location_id=location_id,
        screen_id=screen_id,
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
    tz: str | Unset = "UTC",
    location_id: UUID | Unset = UNSET,
    screen_id: str | Unset = UNSET,
) -> ErrorModel | Uptime | None:
    """How much of the time screens were up

     For the screens you can see: the minutes their player was running (it samples every minute) out of
    the minutes it could have, from its first report on, so a screen paired during the period isn't
    counted down before. Screens whose player hasn't reported (older players) have `reporting` false.
    Also the minutes the display was on or off, where the player can tell, and the same added up by
    location, by day (in `tz`) and in total. The last 5 minutes don't count: players send their samples
    every minute. Everyone who can see screens.

    Args:
        org (str): The organization's id
        from_ (datetime.datetime): From (RFC 3339)
        to (datetime.datetime): Before (RFC 3339)
        tz (str | Unset): IANA time zone for days, e.g. Europe/Lisbon Default: 'UTC'.
        location_id (UUID | Unset): Only screens at this location
        screen_id (str | Unset): Only this screen

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | Uptime
    """

    return sync_detailed(
        org=org,
        client=client,
        from_=from_,
        to=to,
        tz=tz,
        location_id=location_id,
        screen_id=screen_id,
    ).parsed


async def asyncio_detailed(
    org: str,
    *,
    client: AuthenticatedClient,
    from_: datetime.datetime,
    to: datetime.datetime,
    tz: str | Unset = "UTC",
    location_id: UUID | Unset = UNSET,
    screen_id: str | Unset = UNSET,
) -> Response[ErrorModel | Uptime]:
    """How much of the time screens were up

     For the screens you can see: the minutes their player was running (it samples every minute) out of
    the minutes it could have, from its first report on, so a screen paired during the period isn't
    counted down before. Screens whose player hasn't reported (older players) have `reporting` false.
    Also the minutes the display was on or off, where the player can tell, and the same added up by
    location, by day (in `tz`) and in total. The last 5 minutes don't count: players send their samples
    every minute. Everyone who can see screens.

    Args:
        org (str): The organization's id
        from_ (datetime.datetime): From (RFC 3339)
        to (datetime.datetime): Before (RFC 3339)
        tz (str | Unset): IANA time zone for days, e.g. Europe/Lisbon Default: 'UTC'.
        location_id (UUID | Unset): Only screens at this location
        screen_id (str | Unset): Only this screen

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | Uptime]
    """

    kwargs = _get_kwargs(
        org=org,
        from_=from_,
        to=to,
        tz=tz,
        location_id=location_id,
        screen_id=screen_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org: str,
    *,
    client: AuthenticatedClient,
    from_: datetime.datetime,
    to: datetime.datetime,
    tz: str | Unset = "UTC",
    location_id: UUID | Unset = UNSET,
    screen_id: str | Unset = UNSET,
) -> ErrorModel | Uptime | None:
    """How much of the time screens were up

     For the screens you can see: the minutes their player was running (it samples every minute) out of
    the minutes it could have, from its first report on, so a screen paired during the period isn't
    counted down before. Screens whose player hasn't reported (older players) have `reporting` false.
    Also the minutes the display was on or off, where the player can tell, and the same added up by
    location, by day (in `tz`) and in total. The last 5 minutes don't count: players send their samples
    every minute. Everyone who can see screens.

    Args:
        org (str): The organization's id
        from_ (datetime.datetime): From (RFC 3339)
        to (datetime.datetime): Before (RFC 3339)
        tz (str | Unset): IANA time zone for days, e.g. Europe/Lisbon Default: 'UTC'.
        location_id (UUID | Unset): Only screens at this location
        screen_id (str | Unset): Only this screen

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | Uptime
    """

    return (
        await asyncio_detailed(
            org=org,
            client=client,
            from_=from_,
            to=to,
            tz=tz,
            location_id=location_id,
            screen_id=screen_id,
        )
    ).parsed
