from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.planning_output_body import PlanningOutputBody
from ...types import UNSET, Response, Unset


def _get_kwargs(
    org: str,
    *,
    from_: str | Unset = UNSET,
    days: int | Unset = 7,
    location_id: str | Unset = UNSET,
    screen_id: str | Unset = UNSET,
    wall_id: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["from"] = from_

    params["days"] = days

    params["location_id"] = location_id

    params["screen_id"] = screen_id

    params["wall_id"] = wall_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/organizations/{org}/planning".format(
            org=quote(str(org), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorModel | PlanningOutputBody:
    if response.status_code == 200:
        response_200 = PlanningOutputBody.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorModel | PlanningOutputBody]:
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
    from_: str | Unset = UNSET,
    days: int | Unset = 7,
    location_id: str | Unset = UNSET,
    screen_id: str | Unset = UNSET,
    wall_id: str | Unset = UNSET,
) -> Response[ErrorModel | PlanningOutputBody]:
    """What every place will show

     What it will show from now on, as it will show it: deployments, schedule slots and maintenance
    worked out by the rule (the one in effect with the highest priority, then that started last; outside
    a schedule's slots, what's beneath it), one segment per change. Times are when screens switch (each
    screen's location time for schedules). Gaps show nothing. One row per video wall (its screens
    together) and per screen on no wall, by name; narrowed to a location, a screen (its wall when it's
    on one) or a wall. At most 200 rows (more: narrow it down). Needs screens.read.

    Args:
        org (str): The organization's id
        from_ (str | Unset): From when (RFC 3339, or a date: its midnight in UTC); default now.
            Times before now start now
        days (int | Unset): How far ahead, in days Default: 7.
        location_id (str | Unset): Only places at this location
        screen_id (str | Unset): Only this screen (its wall, when it's on one)
        wall_id (str | Unset): Only this video wall

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | PlanningOutputBody]
    """

    kwargs = _get_kwargs(
        org=org,
        from_=from_,
        days=days,
        location_id=location_id,
        screen_id=screen_id,
        wall_id=wall_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org: str,
    *,
    client: AuthenticatedClient,
    from_: str | Unset = UNSET,
    days: int | Unset = 7,
    location_id: str | Unset = UNSET,
    screen_id: str | Unset = UNSET,
    wall_id: str | Unset = UNSET,
) -> ErrorModel | PlanningOutputBody | None:
    """What every place will show

     What it will show from now on, as it will show it: deployments, schedule slots and maintenance
    worked out by the rule (the one in effect with the highest priority, then that started last; outside
    a schedule's slots, what's beneath it), one segment per change. Times are when screens switch (each
    screen's location time for schedules). Gaps show nothing. One row per video wall (its screens
    together) and per screen on no wall, by name; narrowed to a location, a screen (its wall when it's
    on one) or a wall. At most 200 rows (more: narrow it down). Needs screens.read.

    Args:
        org (str): The organization's id
        from_ (str | Unset): From when (RFC 3339, or a date: its midnight in UTC); default now.
            Times before now start now
        days (int | Unset): How far ahead, in days Default: 7.
        location_id (str | Unset): Only places at this location
        screen_id (str | Unset): Only this screen (its wall, when it's on one)
        wall_id (str | Unset): Only this video wall

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | PlanningOutputBody
    """

    return sync_detailed(
        org=org,
        client=client,
        from_=from_,
        days=days,
        location_id=location_id,
        screen_id=screen_id,
        wall_id=wall_id,
    ).parsed


async def asyncio_detailed(
    org: str,
    *,
    client: AuthenticatedClient,
    from_: str | Unset = UNSET,
    days: int | Unset = 7,
    location_id: str | Unset = UNSET,
    screen_id: str | Unset = UNSET,
    wall_id: str | Unset = UNSET,
) -> Response[ErrorModel | PlanningOutputBody]:
    """What every place will show

     What it will show from now on, as it will show it: deployments, schedule slots and maintenance
    worked out by the rule (the one in effect with the highest priority, then that started last; outside
    a schedule's slots, what's beneath it), one segment per change. Times are when screens switch (each
    screen's location time for schedules). Gaps show nothing. One row per video wall (its screens
    together) and per screen on no wall, by name; narrowed to a location, a screen (its wall when it's
    on one) or a wall. At most 200 rows (more: narrow it down). Needs screens.read.

    Args:
        org (str): The organization's id
        from_ (str | Unset): From when (RFC 3339, or a date: its midnight in UTC); default now.
            Times before now start now
        days (int | Unset): How far ahead, in days Default: 7.
        location_id (str | Unset): Only places at this location
        screen_id (str | Unset): Only this screen (its wall, when it's on one)
        wall_id (str | Unset): Only this video wall

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | PlanningOutputBody]
    """

    kwargs = _get_kwargs(
        org=org,
        from_=from_,
        days=days,
        location_id=location_id,
        screen_id=screen_id,
        wall_id=wall_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org: str,
    *,
    client: AuthenticatedClient,
    from_: str | Unset = UNSET,
    days: int | Unset = 7,
    location_id: str | Unset = UNSET,
    screen_id: str | Unset = UNSET,
    wall_id: str | Unset = UNSET,
) -> ErrorModel | PlanningOutputBody | None:
    """What every place will show

     What it will show from now on, as it will show it: deployments, schedule slots and maintenance
    worked out by the rule (the one in effect with the highest priority, then that started last; outside
    a schedule's slots, what's beneath it), one segment per change. Times are when screens switch (each
    screen's location time for schedules). Gaps show nothing. One row per video wall (its screens
    together) and per screen on no wall, by name; narrowed to a location, a screen (its wall when it's
    on one) or a wall. At most 200 rows (more: narrow it down). Needs screens.read.

    Args:
        org (str): The organization's id
        from_ (str | Unset): From when (RFC 3339, or a date: its midnight in UTC); default now.
            Times before now start now
        days (int | Unset): How far ahead, in days Default: 7.
        location_id (str | Unset): Only places at this location
        screen_id (str | Unset): Only this screen (its wall, when it's on one)
        wall_id (str | Unset): Only this video wall

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | PlanningOutputBody
    """

    return (
        await asyncio_detailed(
            org=org,
            client=client,
            from_=from_,
            days=days,
            location_id=location_id,
            screen_id=screen_id,
            wall_id=wall_id,
        )
    ).parsed
