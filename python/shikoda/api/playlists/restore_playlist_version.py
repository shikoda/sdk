from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.library_playlist import LibraryPlaylist
from ...types import Response


def _get_kwargs(
    org: str,
    playlist_id: UUID,
    number: int,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/organizations/{org}/playlists/{playlist_id}/versions/{number}/restore".format(
            org=quote(str(org), safe=""),
            playlist_id=quote(str(playlist_id), safe=""),
            number=quote(str(number), safe=""),
        ),
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> ErrorModel | LibraryPlaylist:
    if response.status_code == 200:
        response_200 = LibraryPlaylist.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorModel | LibraryPlaylist]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org: str,
    playlist_id: UUID,
    number: int,
    *,
    client: AuthenticatedClient,
) -> Response[ErrorModel | LibraryPlaylist]:
    """Bring back an earlier version

     Saves it again as the next version (history is never rewritten). 409 when content it has was deleted
    since. Needs content.write.

    Args:
        org (str): The organization's id
        playlist_id (UUID):
        number (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | LibraryPlaylist]
    """

    kwargs = _get_kwargs(
        org=org,
        playlist_id=playlist_id,
        number=number,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org: str,
    playlist_id: UUID,
    number: int,
    *,
    client: AuthenticatedClient,
) -> ErrorModel | LibraryPlaylist | None:
    """Bring back an earlier version

     Saves it again as the next version (history is never rewritten). 409 when content it has was deleted
    since. Needs content.write.

    Args:
        org (str): The organization's id
        playlist_id (UUID):
        number (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | LibraryPlaylist
    """

    return sync_detailed(
        org=org,
        playlist_id=playlist_id,
        number=number,
        client=client,
    ).parsed


async def asyncio_detailed(
    org: str,
    playlist_id: UUID,
    number: int,
    *,
    client: AuthenticatedClient,
) -> Response[ErrorModel | LibraryPlaylist]:
    """Bring back an earlier version

     Saves it again as the next version (history is never rewritten). 409 when content it has was deleted
    since. Needs content.write.

    Args:
        org (str): The organization's id
        playlist_id (UUID):
        number (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | LibraryPlaylist]
    """

    kwargs = _get_kwargs(
        org=org,
        playlist_id=playlist_id,
        number=number,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org: str,
    playlist_id: UUID,
    number: int,
    *,
    client: AuthenticatedClient,
) -> ErrorModel | LibraryPlaylist | None:
    """Bring back an earlier version

     Saves it again as the next version (history is never rewritten). 409 when content it has was deleted
    since. Needs content.write.

    Args:
        org (str): The organization's id
        playlist_id (UUID):
        number (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | LibraryPlaylist
    """

    return (
        await asyncio_detailed(
            org=org,
            playlist_id=playlist_id,
            number=number,
            client=client,
        )
    ).parsed
