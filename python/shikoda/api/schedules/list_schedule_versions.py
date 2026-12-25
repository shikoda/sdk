from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.schedule_versions_output_body import ScheduleVersionsOutputBody
from ...types import Response


def _get_kwargs(
    org: str,
    schedule_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/organizations/{org}/schedules/{schedule_id}/versions".format(
            org=quote(str(org), safe=""),
            schedule_id=quote(str(schedule_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorModel | ScheduleVersionsOutputBody:
    if response.status_code == 200:
        response_200 = ScheduleVersionsOutputBody.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorModel | ScheduleVersionsOutputBody]:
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
) -> Response[ErrorModel | ScheduleVersionsOutputBody]:
    """A schedule's versions

     Newest first: who saved each, when, and what changed from the one before. Needs content.read.

    Args:
        org (str): The organization's id
        schedule_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | ScheduleVersionsOutputBody]
    """

    kwargs = _get_kwargs(
        org=org,
        schedule_id=schedule_id,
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
) -> ErrorModel | ScheduleVersionsOutputBody | None:
    """A schedule's versions

     Newest first: who saved each, when, and what changed from the one before. Needs content.read.

    Args:
        org (str): The organization's id
        schedule_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | ScheduleVersionsOutputBody
    """

    return sync_detailed(
        org=org,
        schedule_id=schedule_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    org: str,
    schedule_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[ErrorModel | ScheduleVersionsOutputBody]:
    """A schedule's versions

     Newest first: who saved each, when, and what changed from the one before. Needs content.read.

    Args:
        org (str): The organization's id
        schedule_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | ScheduleVersionsOutputBody]
    """

    kwargs = _get_kwargs(
        org=org,
        schedule_id=schedule_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org: str,
    schedule_id: UUID,
    *,
    client: AuthenticatedClient,
) -> ErrorModel | ScheduleVersionsOutputBody | None:
    """A schedule's versions

     Newest first: who saved each, when, and what changed from the one before. Needs content.read.

    Args:
        org (str): The organization's id
        schedule_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | ScheduleVersionsOutputBody
    """

    return (
        await asyncio_detailed(
            org=org,
            schedule_id=schedule_id,
            client=client,
        )
    ).parsed
