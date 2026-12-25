import datetime
from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.audience_output_body import AudienceOutputBody
from ...models.error_model import ErrorModel
from ...models.get_audience_by import GetAudienceBy
from ...types import UNSET, Response, Unset


def _get_kwargs(
    org: str,
    *,
    from_: datetime.datetime,
    to: datetime.datetime,
    tz: str | Unset = "UTC",
    by: GetAudienceBy | Unset = GetAudienceBy.TOTAL,
    location_id: UUID | Unset = UNSET,
    sensor_id: UUID | Unset = UNSET,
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

    json_sensor_id: str | Unset = UNSET
    if not isinstance(sensor_id, Unset):
        json_sensor_id = str(sensor_id)
    params["sensor_id"] = json_sensor_id

    params["screen_id"] = screen_id

    json_content_id: str | Unset = UNSET
    if not isinstance(content_id, Unset):
        json_content_id = str(content_id)
    params["content_id"] = json_content_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/organizations/{org}/audience".format(
            org=quote(str(org), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AudienceOutputBody | ErrorModel:
    if response.status_code == 200:
        response_200 = AudienceOutputBody.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[AudienceOutputBody | ErrorModel]:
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
    by: GetAudienceBy | Unset = GetAudienceBy.TOTAL,
    location_id: UUID | Unset = UNSET,
    sensor_id: UUID | Unset = UNSET,
    screen_id: str | Unset = UNSET,
    content_id: UUID | Unset = UNSET,
) -> Response[AudienceOutputBody | ErrorModel]:
    """How many people came, and what played then

     `by` total, day, weekday_hour, location or sensor: the people sensors counted. `by` content or
    screen: people counted while it was on screen, from players' reports, added up by the hour a few
    minutes after they arrive: each stretch's count, by the share of it the item was on for. They were
    there; nothing says they looked. The same person counts again for another item, screen or visit, so
    don't add those rows up. A key without a row has no counts (no sensor, or it wasn't sending), which
    isn't zero people. Everyone who can see screens.

    Args:
        org (str): The organization's id
        from_ (datetime.datetime): From (RFC 3339)
        to (datetime.datetime): Before (RFC 3339)
        tz (str | Unset): IANA time zone for days and hours, e.g. Europe/Lisbon Default: 'UTC'.
        by (GetAudienceBy | Unset): How to add up Default: GetAudienceBy.TOTAL.
        location_id (UUID | Unset): Only people counted at this location
        sensor_id (UUID | Unset): Only this sensor's counts (not by content or screen)
        screen_id (str | Unset): by content or screen: only on this screen
        content_id (UUID | Unset): by content or screen: only while this content was on

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AudienceOutputBody | ErrorModel]
    """

    kwargs = _get_kwargs(
        org=org,
        from_=from_,
        to=to,
        tz=tz,
        by=by,
        location_id=location_id,
        sensor_id=sensor_id,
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
    by: GetAudienceBy | Unset = GetAudienceBy.TOTAL,
    location_id: UUID | Unset = UNSET,
    sensor_id: UUID | Unset = UNSET,
    screen_id: str | Unset = UNSET,
    content_id: UUID | Unset = UNSET,
) -> AudienceOutputBody | ErrorModel | None:
    """How many people came, and what played then

     `by` total, day, weekday_hour, location or sensor: the people sensors counted. `by` content or
    screen: people counted while it was on screen, from players' reports, added up by the hour a few
    minutes after they arrive: each stretch's count, by the share of it the item was on for. They were
    there; nothing says they looked. The same person counts again for another item, screen or visit, so
    don't add those rows up. A key without a row has no counts (no sensor, or it wasn't sending), which
    isn't zero people. Everyone who can see screens.

    Args:
        org (str): The organization's id
        from_ (datetime.datetime): From (RFC 3339)
        to (datetime.datetime): Before (RFC 3339)
        tz (str | Unset): IANA time zone for days and hours, e.g. Europe/Lisbon Default: 'UTC'.
        by (GetAudienceBy | Unset): How to add up Default: GetAudienceBy.TOTAL.
        location_id (UUID | Unset): Only people counted at this location
        sensor_id (UUID | Unset): Only this sensor's counts (not by content or screen)
        screen_id (str | Unset): by content or screen: only on this screen
        content_id (UUID | Unset): by content or screen: only while this content was on

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AudienceOutputBody | ErrorModel
    """

    return sync_detailed(
        org=org,
        client=client,
        from_=from_,
        to=to,
        tz=tz,
        by=by,
        location_id=location_id,
        sensor_id=sensor_id,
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
    by: GetAudienceBy | Unset = GetAudienceBy.TOTAL,
    location_id: UUID | Unset = UNSET,
    sensor_id: UUID | Unset = UNSET,
    screen_id: str | Unset = UNSET,
    content_id: UUID | Unset = UNSET,
) -> Response[AudienceOutputBody | ErrorModel]:
    """How many people came, and what played then

     `by` total, day, weekday_hour, location or sensor: the people sensors counted. `by` content or
    screen: people counted while it was on screen, from players' reports, added up by the hour a few
    minutes after they arrive: each stretch's count, by the share of it the item was on for. They were
    there; nothing says they looked. The same person counts again for another item, screen or visit, so
    don't add those rows up. A key without a row has no counts (no sensor, or it wasn't sending), which
    isn't zero people. Everyone who can see screens.

    Args:
        org (str): The organization's id
        from_ (datetime.datetime): From (RFC 3339)
        to (datetime.datetime): Before (RFC 3339)
        tz (str | Unset): IANA time zone for days and hours, e.g. Europe/Lisbon Default: 'UTC'.
        by (GetAudienceBy | Unset): How to add up Default: GetAudienceBy.TOTAL.
        location_id (UUID | Unset): Only people counted at this location
        sensor_id (UUID | Unset): Only this sensor's counts (not by content or screen)
        screen_id (str | Unset): by content or screen: only on this screen
        content_id (UUID | Unset): by content or screen: only while this content was on

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AudienceOutputBody | ErrorModel]
    """

    kwargs = _get_kwargs(
        org=org,
        from_=from_,
        to=to,
        tz=tz,
        by=by,
        location_id=location_id,
        sensor_id=sensor_id,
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
    by: GetAudienceBy | Unset = GetAudienceBy.TOTAL,
    location_id: UUID | Unset = UNSET,
    sensor_id: UUID | Unset = UNSET,
    screen_id: str | Unset = UNSET,
    content_id: UUID | Unset = UNSET,
) -> AudienceOutputBody | ErrorModel | None:
    """How many people came, and what played then

     `by` total, day, weekday_hour, location or sensor: the people sensors counted. `by` content or
    screen: people counted while it was on screen, from players' reports, added up by the hour a few
    minutes after they arrive: each stretch's count, by the share of it the item was on for. They were
    there; nothing says they looked. The same person counts again for another item, screen or visit, so
    don't add those rows up. A key without a row has no counts (no sensor, or it wasn't sending), which
    isn't zero people. Everyone who can see screens.

    Args:
        org (str): The organization's id
        from_ (datetime.datetime): From (RFC 3339)
        to (datetime.datetime): Before (RFC 3339)
        tz (str | Unset): IANA time zone for days and hours, e.g. Europe/Lisbon Default: 'UTC'.
        by (GetAudienceBy | Unset): How to add up Default: GetAudienceBy.TOTAL.
        location_id (UUID | Unset): Only people counted at this location
        sensor_id (UUID | Unset): Only this sensor's counts (not by content or screen)
        screen_id (str | Unset): by content or screen: only on this screen
        content_id (UUID | Unset): by content or screen: only while this content was on

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AudienceOutputBody | ErrorModel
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
            sensor_id=sensor_id,
            screen_id=screen_id,
            content_id=content_id,
        )
    ).parsed
