from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.team import Team
from ...types import Response


def _get_kwargs(
    org: str,
    team_id: UUID,
    user_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/organizations/{org}/teams/{team_id}/members/{user_id}".format(
            org=quote(str(org), safe=""),
            team_id=quote(str(team_id), safe=""),
            user_id=quote(str(user_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> ErrorModel | Team:
    if response.status_code == 200:
        response_200 = Team.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[ErrorModel | Team]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org: str,
    team_id: UUID,
    user_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[ErrorModel | Team]:
    """Put someone in a team

     They must be in the organization (invite them first). Needs people.manage.

    Args:
        org (str): The organization's id
        team_id (UUID):
        user_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | Team]
    """

    kwargs = _get_kwargs(
        org=org,
        team_id=team_id,
        user_id=user_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org: str,
    team_id: UUID,
    user_id: UUID,
    *,
    client: AuthenticatedClient,
) -> ErrorModel | Team | None:
    """Put someone in a team

     They must be in the organization (invite them first). Needs people.manage.

    Args:
        org (str): The organization's id
        team_id (UUID):
        user_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | Team
    """

    return sync_detailed(
        org=org,
        team_id=team_id,
        user_id=user_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    org: str,
    team_id: UUID,
    user_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[ErrorModel | Team]:
    """Put someone in a team

     They must be in the organization (invite them first). Needs people.manage.

    Args:
        org (str): The organization's id
        team_id (UUID):
        user_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | Team]
    """

    kwargs = _get_kwargs(
        org=org,
        team_id=team_id,
        user_id=user_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org: str,
    team_id: UUID,
    user_id: UUID,
    *,
    client: AuthenticatedClient,
) -> ErrorModel | Team | None:
    """Put someone in a team

     They must be in the organization (invite them first). Needs people.manage.

    Args:
        org (str): The organization's id
        team_id (UUID):
        user_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | Team
    """

    return (
        await asyncio_detailed(
            org=org,
            team_id=team_id,
            user_id=user_id,
            client=client,
        )
    ).parsed
