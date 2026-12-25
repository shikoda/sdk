from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.result import Result
from ...types import Response


def _get_kwargs(
    org: str,
    screen_id: str,
    command_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/organizations/{org}/screens/{screen_id}/commands/{command_id}".format(
            org=quote(str(org), safe=""),
            screen_id=quote(str(screen_id), safe=""),
            command_id=quote(str(command_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> ErrorModel | Result:
    if response.status_code == 200:
        response_200 = Result.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorModel | Result]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org: str,
    screen_id: str,
    command_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[ErrorModel | Result]:
    """How a command went

     pending until the player answers (failed if it didn't pick it up within a minute), then done or
    failed with the player's reason. Kept for 10 minutes.

    Args:
        org (str): The organization's id
        screen_id (str):
        command_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | Result]
    """

    kwargs = _get_kwargs(
        org=org,
        screen_id=screen_id,
        command_id=command_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org: str,
    screen_id: str,
    command_id: UUID,
    *,
    client: AuthenticatedClient,
) -> ErrorModel | Result | None:
    """How a command went

     pending until the player answers (failed if it didn't pick it up within a minute), then done or
    failed with the player's reason. Kept for 10 minutes.

    Args:
        org (str): The organization's id
        screen_id (str):
        command_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | Result
    """

    return sync_detailed(
        org=org,
        screen_id=screen_id,
        command_id=command_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    org: str,
    screen_id: str,
    command_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[ErrorModel | Result]:
    """How a command went

     pending until the player answers (failed if it didn't pick it up within a minute), then done or
    failed with the player's reason. Kept for 10 minutes.

    Args:
        org (str): The organization's id
        screen_id (str):
        command_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | Result]
    """

    kwargs = _get_kwargs(
        org=org,
        screen_id=screen_id,
        command_id=command_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org: str,
    screen_id: str,
    command_id: UUID,
    *,
    client: AuthenticatedClient,
) -> ErrorModel | Result | None:
    """How a command went

     pending until the player answers (failed if it didn't pick it up within a minute), then done or
    failed with the player's reason. Kept for 10 minutes.

    Args:
        org (str): The organization's id
        screen_id (str):
        command_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | Result
    """

    return (
        await asyncio_detailed(
            org=org,
            screen_id=screen_id,
            command_id=command_id,
            client=client,
        )
    ).parsed
