from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.playlist_rows_output_body import PlaylistRowsOutputBody
from ...types import Response


def _get_kwargs(
    org: str,
    playlist_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/organizations/{org}/playlists/{playlist_id}/rows".format(
            org=quote(str(org), safe=""),
            playlist_id=quote(str(playlist_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorModel | PlaylistRowsOutputBody:
    if response.status_code == 200:
        response_200 = PlaylistRowsOutputBody.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorModel | PlaylistRowsOutputBody]:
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
) -> Response[ErrorModel | PlaylistRowsOutputBody]:
    """Get a playlist as data

     What a widget's playlist setting gives it: a row per item the playlist shows now (kind image or
    video, url, poster, name, seconds).

    Args:
        org (str): The organization's id
        playlist_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | PlaylistRowsOutputBody]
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
) -> ErrorModel | PlaylistRowsOutputBody | None:
    """Get a playlist as data

     What a widget's playlist setting gives it: a row per item the playlist shows now (kind image or
    video, url, poster, name, seconds).

    Args:
        org (str): The organization's id
        playlist_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | PlaylistRowsOutputBody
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
) -> Response[ErrorModel | PlaylistRowsOutputBody]:
    """Get a playlist as data

     What a widget's playlist setting gives it: a row per item the playlist shows now (kind image or
    video, url, poster, name, seconds).

    Args:
        org (str): The organization's id
        playlist_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | PlaylistRowsOutputBody]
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
) -> ErrorModel | PlaylistRowsOutputBody | None:
    """Get a playlist as data

     What a widget's playlist setting gives it: a row per item the playlist shows now (kind image or
    video, url, poster, name, seconds).

    Args:
        org (str): The organization's id
        playlist_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | PlaylistRowsOutputBody
    """

    return (
        await asyncio_detailed(
            org=org,
            playlist_id=playlist_id,
            client=client,
        )
    ).parsed
