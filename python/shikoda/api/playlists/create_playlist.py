from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.library_playlist import LibraryPlaylist
from ...models.playlist_body import PlaylistBody
from ...types import Response


def _get_kwargs(
    org: str,
    *,
    body: PlaylistBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/organizations/{org}/playlists".format(
            org=quote(str(org), safe=""),
        ),
    }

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
    *,
    client: AuthenticatedClient,
    body: PlaylistBody,
) -> Response[ErrorModel | LibraryPlaylist]:
    """Make a playlist

     Needs content.write. A sequence's items are content from the library, in order. A flow (kind graph)
    is content connected by edges: after the start and each node, screens take the first of its edges
    whose conditions hold; a source's last edge has no conditions. It can't loop back, and every node
    must be reached from the start and lead on to the end.

    Args:
        org (str): The organization's id
        body (PlaylistBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | LibraryPlaylist]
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
    body: PlaylistBody,
) -> ErrorModel | LibraryPlaylist | None:
    """Make a playlist

     Needs content.write. A sequence's items are content from the library, in order. A flow (kind graph)
    is content connected by edges: after the start and each node, screens take the first of its edges
    whose conditions hold; a source's last edge has no conditions. It can't loop back, and every node
    must be reached from the start and lead on to the end.

    Args:
        org (str): The organization's id
        body (PlaylistBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | LibraryPlaylist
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
    body: PlaylistBody,
) -> Response[ErrorModel | LibraryPlaylist]:
    """Make a playlist

     Needs content.write. A sequence's items are content from the library, in order. A flow (kind graph)
    is content connected by edges: after the start and each node, screens take the first of its edges
    whose conditions hold; a source's last edge has no conditions. It can't loop back, and every node
    must be reached from the start and lead on to the end.

    Args:
        org (str): The organization's id
        body (PlaylistBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | LibraryPlaylist]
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
    body: PlaylistBody,
) -> ErrorModel | LibraryPlaylist | None:
    """Make a playlist

     Needs content.write. A sequence's items are content from the library, in order. A flow (kind graph)
    is content connected by edges: after the start and each node, screens take the first of its edges
    whose conditions hold; a source's last edge has no conditions. It can't loop back, and every node
    must be reached from the start and lead on to the end.

    Args:
        org (str): The organization's id
        body (PlaylistBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | LibraryPlaylist
    """

    return (
        await asyncio_detailed(
            org=org,
            client=client,
            body=body,
        )
    ).parsed
