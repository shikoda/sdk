from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...types import Response


def _get_kwargs(
    org: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/organizations/{org}/library-events".format(
            org=quote(str(org), safe=""),
        ),
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Any | ErrorModel:
    if response.status_code == 200:
        response_200 = cast(Any, None)
        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Any | ErrorModel]:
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
) -> Response[Any | ErrorModel]:
    """Playlists and content changing, as it happens

     Server-sent events, one per saved change to a playlist or content item (designs and components
    included): `event: change` with `{type, id, version, deleted?, by: {id, name, picture}, via?}`, via
    naming the assistant or connected app that made it for them. Editors use it to say someone else
    changed what they show, or to show what the person's AI just did. `type: data` (just `id`) says the
    values of a data source, or of a playlist read as data, changed: previews read them again, as
    screens do. A comment every 20 seconds keeps the stream open. Needs content.read.

    Args:
        org (str): The organization's id

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ErrorModel]
    """

    kwargs = _get_kwargs(
        org=org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org: str,
    *,
    client: AuthenticatedClient,
) -> Any | ErrorModel | None:
    """Playlists and content changing, as it happens

     Server-sent events, one per saved change to a playlist or content item (designs and components
    included): `event: change` with `{type, id, version, deleted?, by: {id, name, picture}, via?}`, via
    naming the assistant or connected app that made it for them. Editors use it to say someone else
    changed what they show, or to show what the person's AI just did. `type: data` (just `id`) says the
    values of a data source, or of a playlist read as data, changed: previews read them again, as
    screens do. A comment every 20 seconds keeps the stream open. Needs content.read.

    Args:
        org (str): The organization's id

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ErrorModel
    """

    return sync_detailed(
        org=org,
        client=client,
    ).parsed


async def asyncio_detailed(
    org: str,
    *,
    client: AuthenticatedClient,
) -> Response[Any | ErrorModel]:
    """Playlists and content changing, as it happens

     Server-sent events, one per saved change to a playlist or content item (designs and components
    included): `event: change` with `{type, id, version, deleted?, by: {id, name, picture}, via?}`, via
    naming the assistant or connected app that made it for them. Editors use it to say someone else
    changed what they show, or to show what the person's AI just did. `type: data` (just `id`) says the
    values of a data source, or of a playlist read as data, changed: previews read them again, as
    screens do. A comment every 20 seconds keeps the stream open. Needs content.read.

    Args:
        org (str): The organization's id

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ErrorModel]
    """

    kwargs = _get_kwargs(
        org=org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org: str,
    *,
    client: AuthenticatedClient,
) -> Any | ErrorModel | None:
    """Playlists and content changing, as it happens

     Server-sent events, one per saved change to a playlist or content item (designs and components
    included): `event: change` with `{type, id, version, deleted?, by: {id, name, picture}, via?}`, via
    naming the assistant or connected app that made it for them. Editors use it to say someone else
    changed what they show, or to show what the person's AI just did. `type: data` (just `id`) says the
    values of a data source, or of a playlist read as data, changed: previews read them again, as
    screens do. A comment every 20 seconds keeps the stream open. Needs content.read.

    Args:
        org (str): The organization's id

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ErrorModel
    """

    return (
        await asyncio_detailed(
            org=org,
            client=client,
        )
    ).parsed
