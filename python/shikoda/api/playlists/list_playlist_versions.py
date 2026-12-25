from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.playlist_versions_output_body import PlaylistVersionsOutputBody
from ...types import Response


def _get_kwargs(
    org: str,
    playlist_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/organizations/{org}/playlists/{playlist_id}/versions".format(
            org=quote(str(org), safe=""),
            playlist_id=quote(str(playlist_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorModel | PlaylistVersionsOutputBody:
    if response.status_code == 200:
        response_200 = PlaylistVersionsOutputBody.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorModel | PlaylistVersionsOutputBody]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org: str,
    playlist_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[ErrorModel | PlaylistVersionsOutputBody]:
    """A playlist's versions

     Newest first: who saved each, when, and what changed from the one before. Needs content.read.

    Args:
        org (str): The organization's id
        playlist_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | PlaylistVersionsOutputBody]
    """

    kwargs = _get_kwargs(
        org=org,
        playlist_id=playlist_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org: str,
    playlist_id: UUID,
    *,
    client: AuthenticatedClient,
) -> ErrorModel | PlaylistVersionsOutputBody | None:
    """A playlist's versions

     Newest first: who saved each, when, and what changed from the one before. Needs content.read.

    Args:
        org (str): The organization's id
        playlist_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | PlaylistVersionsOutputBody
    """

    return sync_detailed(
        org=org,
        playlist_id=playlist_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    org: str,
    playlist_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[ErrorModel | PlaylistVersionsOutputBody]:
    """A playlist's versions

     Newest first: who saved each, when, and what changed from the one before. Needs content.read.

    Args:
        org (str): The organization's id
        playlist_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | PlaylistVersionsOutputBody]
    """

    kwargs = _get_kwargs(
        org=org,
        playlist_id=playlist_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org: str,
    playlist_id: UUID,
    *,
    client: AuthenticatedClient,
) -> ErrorModel | PlaylistVersionsOutputBody | None:
    """A playlist's versions

     Newest first: who saved each, when, and what changed from the one before. Needs content.read.

    Args:
        org (str): The organization's id
        playlist_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | PlaylistVersionsOutputBody
    """

    return (
        await asyncio_detailed(
            org=org,
            playlist_id=playlist_id,
            client=client,
        )
    ).parsed
