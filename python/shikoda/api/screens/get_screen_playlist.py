from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.playlist_output_body import PlaylistOutputBody
from ...types import Response


def _get_kwargs(
    org: str,
    screen_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/organizations/{org}/screens/{screen_id}/playlist".format(
            org=quote(str(org), safe=""),
            screen_id=quote(str(screen_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorModel | PlaylistOutputBody:
    if response.status_code == 200:
        response_200 = PlaylistOutputBody.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorModel | PlaylistOutputBody]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org: str,
    screen_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[ErrorModel | PlaylistOutputBody]:
    """What a screen plays

     Exactly what it plays, with URLs: a copy of its deployment's playlist (see deployments). 404 when it
    has nothing.

    Args:
        org (str): The organization's id
        screen_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | PlaylistOutputBody]
    """

    kwargs = _get_kwargs(
        org=org,
        screen_id=screen_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org: str,
    screen_id: str,
    *,
    client: AuthenticatedClient,
) -> ErrorModel | PlaylistOutputBody | None:
    """What a screen plays

     Exactly what it plays, with URLs: a copy of its deployment's playlist (see deployments). 404 when it
    has nothing.

    Args:
        org (str): The organization's id
        screen_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | PlaylistOutputBody
    """

    return sync_detailed(
        org=org,
        screen_id=screen_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    org: str,
    screen_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[ErrorModel | PlaylistOutputBody]:
    """What a screen plays

     Exactly what it plays, with URLs: a copy of its deployment's playlist (see deployments). 404 when it
    has nothing.

    Args:
        org (str): The organization's id
        screen_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | PlaylistOutputBody]
    """

    kwargs = _get_kwargs(
        org=org,
        screen_id=screen_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org: str,
    screen_id: str,
    *,
    client: AuthenticatedClient,
) -> ErrorModel | PlaylistOutputBody | None:
    """What a screen plays

     Exactly what it plays, with URLs: a copy of its deployment's playlist (see deployments). 404 when it
    has nothing.

    Args:
        org (str): The organization's id
        screen_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | PlaylistOutputBody
    """

    return (
        await asyncio_detailed(
            org=org,
            screen_id=screen_id,
            client=client,
        )
    ).parsed
