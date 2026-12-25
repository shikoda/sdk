from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.plan_output_body import PlanOutputBody
from ...types import UNSET, Response, Unset


def _get_kwargs(
    org: str,
    wall_id: UUID,
    *,
    from_: str | Unset = UNSET,
    days: int | Unset = 7,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["from"] = from_

    params["days"] = days

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/organizations/{org}/walls/{wall_id}/plan".format(
            org=quote(str(org), safe=""),
            wall_id=quote(str(wall_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> ErrorModel | PlanOutputBody:
    if response.status_code == 200:
        response_200 = PlanOutputBody.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorModel | PlanOutputBody]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org: str,
    wall_id: UUID,
    *,
    client: AuthenticatedClient,
    from_: str | Unset = UNSET,
    days: int | Unset = 7,
) -> Response[ErrorModel | PlanOutputBody]:
    """What a video wall will show

     What it will show from now on, as it will show it: deployments, schedule slots and maintenance
    worked out by the rule (the one in effect with the highest priority, then that started last; outside
    a schedule's slots, what's beneath it), one segment per change. Times are when screens switch (each
    screen's location time for schedules). Gaps show nothing. All its screens show the same. Needs
    screens.read.

    Args:
        org (str): The organization's id
        wall_id (UUID):
        from_ (str | Unset): From when (RFC 3339, or a date: its midnight in UTC); default now.
            Times before now start now
        days (int | Unset): How far ahead, in days Default: 7.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | PlanOutputBody]
    """

    kwargs = _get_kwargs(
        org=org,
        wall_id=wall_id,
        from_=from_,
        days=days,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org: str,
    wall_id: UUID,
    *,
    client: AuthenticatedClient,
    from_: str | Unset = UNSET,
    days: int | Unset = 7,
) -> ErrorModel | PlanOutputBody | None:
    """What a video wall will show

     What it will show from now on, as it will show it: deployments, schedule slots and maintenance
    worked out by the rule (the one in effect with the highest priority, then that started last; outside
    a schedule's slots, what's beneath it), one segment per change. Times are when screens switch (each
    screen's location time for schedules). Gaps show nothing. All its screens show the same. Needs
    screens.read.

    Args:
        org (str): The organization's id
        wall_id (UUID):
        from_ (str | Unset): From when (RFC 3339, or a date: its midnight in UTC); default now.
            Times before now start now
        days (int | Unset): How far ahead, in days Default: 7.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | PlanOutputBody
    """

    return sync_detailed(
        org=org,
        wall_id=wall_id,
        client=client,
        from_=from_,
        days=days,
    ).parsed


async def asyncio_detailed(
    org: str,
    wall_id: UUID,
    *,
    client: AuthenticatedClient,
    from_: str | Unset = UNSET,
    days: int | Unset = 7,
) -> Response[ErrorModel | PlanOutputBody]:
    """What a video wall will show

     What it will show from now on, as it will show it: deployments, schedule slots and maintenance
    worked out by the rule (the one in effect with the highest priority, then that started last; outside
    a schedule's slots, what's beneath it), one segment per change. Times are when screens switch (each
    screen's location time for schedules). Gaps show nothing. All its screens show the same. Needs
    screens.read.

    Args:
        org (str): The organization's id
        wall_id (UUID):
        from_ (str | Unset): From when (RFC 3339, or a date: its midnight in UTC); default now.
            Times before now start now
        days (int | Unset): How far ahead, in days Default: 7.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | PlanOutputBody]
    """

    kwargs = _get_kwargs(
        org=org,
        wall_id=wall_id,
        from_=from_,
        days=days,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org: str,
    wall_id: UUID,
    *,
    client: AuthenticatedClient,
    from_: str | Unset = UNSET,
    days: int | Unset = 7,
) -> ErrorModel | PlanOutputBody | None:
    """What a video wall will show

     What it will show from now on, as it will show it: deployments, schedule slots and maintenance
    worked out by the rule (the one in effect with the highest priority, then that started last; outside
    a schedule's slots, what's beneath it), one segment per change. Times are when screens switch (each
    screen's location time for schedules). Gaps show nothing. All its screens show the same. Needs
    screens.read.

    Args:
        org (str): The organization's id
        wall_id (UUID):
        from_ (str | Unset): From when (RFC 3339, or a date: its midnight in UTC); default now.
            Times before now start now
        days (int | Unset): How far ahead, in days Default: 7.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | PlanOutputBody
    """

    return (
        await asyncio_detailed(
            org=org,
            wall_id=wall_id,
            client=client,
            from_=from_,
            days=days,
        )
    ).parsed
