from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.duplicate_playlist_input_body import DuplicatePlaylistInputBody
from ...models.error_model import ErrorModel
from ...models.library_playlist import LibraryPlaylist
from ...types import UNSET, Response, Unset


def _get_kwargs(
    org: str,
    playlist_id: UUID,
    *,
    body: DuplicatePlaylistInputBody | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/organizations/{org}/playlists/{playlist_id}/duplicate".format(
            org=quote(str(org), safe=""),
            playlist_id=quote(str(playlist_id), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> ErrorModel | LibraryPlaylist:
    if response.status_code == 201:
        response_201 = LibraryPlaylist.from_dict(response.json())

        return response_201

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
    *,
    client: AuthenticatedClient,
    body: DuplicatePlaylistInputBody | Unset = UNSET,
) -> Response[ErrorModel | LibraryPlaylist]:
    """Duplicate a playlist

     A new playlist (version 1) exactly like the latest version or the one given, items pinning the same
    content versions. Named “… (copy)” unless a name is given. 409 when content it has was deleted
    since. Needs content.write.

    Args:
        org (str): The organization's id
        playlist_id (UUID):
        body (DuplicatePlaylistInputBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | LibraryPlaylist]
    """

    kwargs = _get_kwargs(
        org=org,
        playlist_id=playlist_id,
        body=body,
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
    body: DuplicatePlaylistInputBody | Unset = UNSET,
) -> ErrorModel | LibraryPlaylist | None:
    """Duplicate a playlist

     A new playlist (version 1) exactly like the latest version or the one given, items pinning the same
    content versions. Named “… (copy)” unless a name is given. 409 when content it has was deleted
    since. Needs content.write.

    Args:
        org (str): The organization's id
        playlist_id (UUID):
        body (DuplicatePlaylistInputBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | LibraryPlaylist
    """

    return sync_detailed(
        org=org,
        playlist_id=playlist_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    org: str,
    playlist_id: UUID,
    *,
    client: AuthenticatedClient,
    body: DuplicatePlaylistInputBody | Unset = UNSET,
) -> Response[ErrorModel | LibraryPlaylist]:
    """Duplicate a playlist

     A new playlist (version 1) exactly like the latest version or the one given, items pinning the same
    content versions. Named “… (copy)” unless a name is given. 409 when content it has was deleted
    since. Needs content.write.

    Args:
        org (str): The organization's id
        playlist_id (UUID):
        body (DuplicatePlaylistInputBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | LibraryPlaylist]
    """

    kwargs = _get_kwargs(
        org=org,
        playlist_id=playlist_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org: str,
    playlist_id: UUID,
    *,
    client: AuthenticatedClient,
    body: DuplicatePlaylistInputBody | Unset = UNSET,
) -> ErrorModel | LibraryPlaylist | None:
    """Duplicate a playlist

     A new playlist (version 1) exactly like the latest version or the one given, items pinning the same
    content versions. Named “… (copy)” unless a name is given. 409 when content it has was deleted
    since. Needs content.write.

    Args:
        org (str): The organization's id
        playlist_id (UUID):
        body (DuplicatePlaylistInputBody | Unset):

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
            client=client,
            body=body,
        )
    ).parsed
