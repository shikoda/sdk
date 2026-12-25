from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.schedule import Schedule
from ...models.schedule_body import ScheduleBody
from ...types import Response


def _get_kwargs(
    org: str,
    *,
    body: ScheduleBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/organizations/{org}/schedules".format(
            org=quote(str(org), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> ErrorModel | Schedule:
    if response.status_code == 201:
        response_201 = Schedule.from_dict(response.json())

        return response_201

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorModel | Schedule]:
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
    body: ScheduleBody,
) -> Response[ErrorModel | Schedule]:
    """Make a schedule

     A schedule says which playlist or design screens show when: slots (a playlist_id or a design's
    content_id) of days, hours (HH:MM, end excluded, wrapping past midnight) and optional dates (YYYY-
    MM-DD), read in each screen's location's time zone. The first slot that covers a moment wins, so put
    exceptions (holidays, campaigns) first. Where no slot does, screens show what's deployed beneath the
    schedule. Players switch on time by themselves. Slots pin their playlist's current version. Needs
    content.write.

    Args:
        org (str): The organization's id
        body (ScheduleBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | Schedule]
    """

    kwargs = _get_kwargs(
        org=org,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org: str,
    *,
    client: AuthenticatedClient,
    body: ScheduleBody,
) -> ErrorModel | Schedule | None:
    """Make a schedule

     A schedule says which playlist or design screens show when: slots (a playlist_id or a design's
    content_id) of days, hours (HH:MM, end excluded, wrapping past midnight) and optional dates (YYYY-
    MM-DD), read in each screen's location's time zone. The first slot that covers a moment wins, so put
    exceptions (holidays, campaigns) first. Where no slot does, screens show what's deployed beneath the
    schedule. Players switch on time by themselves. Slots pin their playlist's current version. Needs
    content.write.

    Args:
        org (str): The organization's id
        body (ScheduleBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | Schedule
    """

    return sync_detailed(
        org=org,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    org: str,
    *,
    client: AuthenticatedClient,
    body: ScheduleBody,
) -> Response[ErrorModel | Schedule]:
    """Make a schedule

     A schedule says which playlist or design screens show when: slots (a playlist_id or a design's
    content_id) of days, hours (HH:MM, end excluded, wrapping past midnight) and optional dates (YYYY-
    MM-DD), read in each screen's location's time zone. The first slot that covers a moment wins, so put
    exceptions (holidays, campaigns) first. Where no slot does, screens show what's deployed beneath the
    schedule. Players switch on time by themselves. Slots pin their playlist's current version. Needs
    content.write.

    Args:
        org (str): The organization's id
        body (ScheduleBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | Schedule]
    """

    kwargs = _get_kwargs(
        org=org,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org: str,
    *,
    client: AuthenticatedClient,
    body: ScheduleBody,
) -> ErrorModel | Schedule | None:
    """Make a schedule

     A schedule says which playlist or design screens show when: slots (a playlist_id or a design's
    content_id) of days, hours (HH:MM, end excluded, wrapping past midnight) and optional dates (YYYY-
    MM-DD), read in each screen's location's time zone. The first slot that covers a moment wins, so put
    exceptions (holidays, campaigns) first. Where no slot does, screens show what's deployed beneath the
    schedule. Players switch on time by themselves. Slots pin their playlist's current version. Needs
    content.write.

    Args:
        org (str): The organization's id
        body (ScheduleBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | Schedule
    """

    return (
        await asyncio_detailed(
            org=org,
            client=client,
            body=body,
        )
    ).parsed
