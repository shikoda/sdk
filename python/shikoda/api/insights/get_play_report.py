import datetime
from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.get_play_report_by import GetPlayReportBy
from ...models.play_report_output_body import PlayReportOutputBody
from ...types import UNSET, Response, Unset


def _get_kwargs(
    org: str,
    *,
    from_: datetime.datetime,
    to: datetime.datetime,
    tz: str | Unset = "UTC",
    by: GetPlayReportBy | Unset = GetPlayReportBy.TOTAL,
    location_id: UUID | Unset = UNSET,
    screen_id: str | Unset = UNSET,
    content_id: UUID | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_from_ = from_.isoformat()
    params["from"] = json_from_

    json_to = to.isoformat()
    params["to"] = json_to

    params["tz"] = tz

    json_by: str | Unset = UNSET
    if not isinstance(by, Unset):
        json_by = by.value

    params["by"] = json_by

    json_location_id: str | Unset = UNSET
    if not isinstance(location_id, Unset):
        json_location_id = str(location_id)
    params["location_id"] = json_location_id

    params["screen_id"] = screen_id

    json_content_id: str | Unset = UNSET
    if not isinstance(content_id, Unset):
        json_content_id = str(content_id)
    params["content_id"] = json_content_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/organizations/{org}/play-report".format(
            org=quote(str(org), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorModel | PlayReportOutputBody:
    if response.status_code == 200:
        response_200 = PlayReportOutputBody.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorModel | PlayReportOutputBody]:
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
    by: GetPlayReportBy | Unset = GetPlayReportBy.TOTAL,
    location_id: UUID | Unset = UNSET,
    screen_id: str | Unset = UNSET,
    content_id: UUID | Unset = UNSET,
) -> Response[ErrorModel | PlayReportOutputBody]:
    """What screens played

     Plays (to the end), cut short and failed, and time on screen, from players' reports, for the screens
    you can see, added up `by` day, content, screen, location, weekday and hour, or hour and content; or
    `heard`: the hours each screen was heard from, with its minutes sampled and display on/off.
    `minutes` come from what players saw on screen each minute (content in a design's region counts
    too), so items that stay up for hours count even when no play ends. Days and hours are in `tz`.
    Everyone who can see screens.

    Args:
        org (str): The organization's id
        from_ (datetime.datetime): From (RFC 3339)
        to (datetime.datetime): Before (RFC 3339)
        tz (str | Unset): IANA time zone for days and hours, e.g. Europe/Lisbon Default: 'UTC'.
        by (GetPlayReportBy | Unset): How to add up Default: GetPlayReportBy.TOTAL.
        location_id (UUID | Unset): Only plays at this location
        screen_id (str | Unset): Only this screen's
        content_id (UUID | Unset): Only this content's

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | PlayReportOutputBody]
    """

    kwargs = _get_kwargs(
        org=org,
        from_=from_,
        to=to,
        tz=tz,
        by=by,
        location_id=location_id,
        screen_id=screen_id,
        content_id=content_id,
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
    by: GetPlayReportBy | Unset = GetPlayReportBy.TOTAL,
    location_id: UUID | Unset = UNSET,
    screen_id: str | Unset = UNSET,
    content_id: UUID | Unset = UNSET,
) -> ErrorModel | PlayReportOutputBody | None:
    """What screens played

     Plays (to the end), cut short and failed, and time on screen, from players' reports, for the screens
    you can see, added up `by` day, content, screen, location, weekday and hour, or hour and content; or
    `heard`: the hours each screen was heard from, with its minutes sampled and display on/off.
    `minutes` come from what players saw on screen each minute (content in a design's region counts
    too), so items that stay up for hours count even when no play ends. Days and hours are in `tz`.
    Everyone who can see screens.

    Args:
        org (str): The organization's id
        from_ (datetime.datetime): From (RFC 3339)
        to (datetime.datetime): Before (RFC 3339)
        tz (str | Unset): IANA time zone for days and hours, e.g. Europe/Lisbon Default: 'UTC'.
        by (GetPlayReportBy | Unset): How to add up Default: GetPlayReportBy.TOTAL.
        location_id (UUID | Unset): Only plays at this location
        screen_id (str | Unset): Only this screen's
        content_id (UUID | Unset): Only this content's

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | PlayReportOutputBody
    """

    return sync_detailed(
        org=org,
        client=client,
        from_=from_,
        to=to,
        tz=tz,
        by=by,
        location_id=location_id,
        screen_id=screen_id,
        content_id=content_id,
    ).parsed


async def asyncio_detailed(
    org: str,
    *,
    client: AuthenticatedClient,
    from_: datetime.datetime,
    to: datetime.datetime,
    tz: str | Unset = "UTC",
    by: GetPlayReportBy | Unset = GetPlayReportBy.TOTAL,
    location_id: UUID | Unset = UNSET,
    screen_id: str | Unset = UNSET,
    content_id: UUID | Unset = UNSET,
) -> Response[ErrorModel | PlayReportOutputBody]:
    """What screens played

     Plays (to the end), cut short and failed, and time on screen, from players' reports, for the screens
    you can see, added up `by` day, content, screen, location, weekday and hour, or hour and content; or
    `heard`: the hours each screen was heard from, with its minutes sampled and display on/off.
    `minutes` come from what players saw on screen each minute (content in a design's region counts
    too), so items that stay up for hours count even when no play ends. Days and hours are in `tz`.
    Everyone who can see screens.

    Args:
        org (str): The organization's id
        from_ (datetime.datetime): From (RFC 3339)
        to (datetime.datetime): Before (RFC 3339)
        tz (str | Unset): IANA time zone for days and hours, e.g. Europe/Lisbon Default: 'UTC'.
        by (GetPlayReportBy | Unset): How to add up Default: GetPlayReportBy.TOTAL.
        location_id (UUID | Unset): Only plays at this location
        screen_id (str | Unset): Only this screen's
        content_id (UUID | Unset): Only this content's

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | PlayReportOutputBody]
    """

    kwargs = _get_kwargs(
        org=org,
        from_=from_,
        to=to,
        tz=tz,
        by=by,
        location_id=location_id,
        screen_id=screen_id,
        content_id=content_id,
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
    by: GetPlayReportBy | Unset = GetPlayReportBy.TOTAL,
    location_id: UUID | Unset = UNSET,
    screen_id: str | Unset = UNSET,
    content_id: UUID | Unset = UNSET,
) -> ErrorModel | PlayReportOutputBody | None:
    """What screens played

     Plays (to the end), cut short and failed, and time on screen, from players' reports, for the screens
    you can see, added up `by` day, content, screen, location, weekday and hour, or hour and content; or
    `heard`: the hours each screen was heard from, with its minutes sampled and display on/off.
    `minutes` come from what players saw on screen each minute (content in a design's region counts
    too), so items that stay up for hours count even when no play ends. Days and hours are in `tz`.
    Everyone who can see screens.

    Args:
        org (str): The organization's id
        from_ (datetime.datetime): From (RFC 3339)
        to (datetime.datetime): Before (RFC 3339)
        tz (str | Unset): IANA time zone for days and hours, e.g. Europe/Lisbon Default: 'UTC'.
        by (GetPlayReportBy | Unset): How to add up Default: GetPlayReportBy.TOTAL.
        location_id (UUID | Unset): Only plays at this location
        screen_id (str | Unset): Only this screen's
        content_id (UUID | Unset): Only this content's

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | PlayReportOutputBody
    """

    return (
        await asyncio_detailed(
            org=org,
            client=client,
            from_=from_,
            to=to,
            tz=tz,
            by=by,
            location_id=location_id,
            screen_id=screen_id,
            content_id=content_id,
        )
    ).parsed
