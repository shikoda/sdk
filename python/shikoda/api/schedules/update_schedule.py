from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.schedule import Schedule
from ...models.schedule_body import ScheduleBody
from ...types import Response


def _get_kwargs(
    org: str,
    schedule_id: UUID,
    *,
    body: ScheduleBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/v1/organizations/{org}/schedules/{schedule_id}".format(
            org=quote(str(org), safe=""),
            schedule_id=quote(str(schedule_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> ErrorModel | Schedule:
    if response.status_code == 200:
        response_200 = Schedule.from_dict(response.json())

        return response_200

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
    schedule_id: UUID,
    *,
    client: AuthenticatedClient,
    body: ScheduleBody,
) -> Response[ErrorModel | Schedule]:
    """Change a schedule

     Send what changes; slots replace the whole list. A change is saved as the next version (slots pin
    their playlist's current version); it reaches screens only through deployments that follow the
    latest. With base_version, 409 when someone saved a newer one since. Needs content.write.

    Args:
        org (str): The organization's id
        schedule_id (UUID):
        body (ScheduleBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | Schedule]
    """

    kwargs = _get_kwargs(
        org=org,
        schedule_id=schedule_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org: str,
    schedule_id: UUID,
    *,
    client: AuthenticatedClient,
    body: ScheduleBody,
) -> ErrorModel | Schedule | None:
    """Change a schedule

     Send what changes; slots replace the whole list. A change is saved as the next version (slots pin
    their playlist's current version); it reaches screens only through deployments that follow the
    latest. With base_version, 409 when someone saved a newer one since. Needs content.write.

    Args:
        org (str): The organization's id
        schedule_id (UUID):
        body (ScheduleBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | Schedule
    """

    return sync_detailed(
        org=org,
        schedule_id=schedule_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    org: str,
    schedule_id: UUID,
    *,
    client: AuthenticatedClient,
    body: ScheduleBody,
) -> Response[ErrorModel | Schedule]:
    """Change a schedule

     Send what changes; slots replace the whole list. A change is saved as the next version (slots pin
    their playlist's current version); it reaches screens only through deployments that follow the
    latest. With base_version, 409 when someone saved a newer one since. Needs content.write.

    Args:
        org (str): The organization's id
        schedule_id (UUID):
        body (ScheduleBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | Schedule]
    """

    kwargs = _get_kwargs(
        org=org,
        schedule_id=schedule_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org: str,
    schedule_id: UUID,
    *,
    client: AuthenticatedClient,
    body: ScheduleBody,
) -> ErrorModel | Schedule | None:
    """Change a schedule

     Send what changes; slots replace the whole list. A change is saved as the next version (slots pin
    their playlist's current version); it reaches screens only through deployments that follow the
    latest. With base_version, 409 when someone saved a newer one since. Needs content.write.

    Args:
        org (str): The organization's id
        schedule_id (UUID):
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
            schedule_id=schedule_id,
            client=client,
            body=body,
        )
    ).parsed
