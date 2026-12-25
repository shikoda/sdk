from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.list_playlists_kind_type_0_item import ListPlaylistsKindType0Item
from ...models.list_playlists_output_body import ListPlaylistsOutputBody
from ...models.list_playlists_used import ListPlaylistsUsed
from ...types import UNSET, Response, Unset


def _get_kwargs(
    org: str,
    *,
    kind: list[ListPlaylistsKindType0Item] | None | Unset = UNSET,
    used: ListPlaylistsUsed | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_kind: list[str] | None | Unset
    if isinstance(kind, Unset):
        json_kind = UNSET
    elif isinstance(kind, list):
        json_kind = []
        for kind_type_0_item_data in kind:
            kind_type_0_item = kind_type_0_item_data.value
            json_kind.append(kind_type_0_item)

    else:
        json_kind = kind
    params["kind"] = json_kind

    json_used: str | Unset = UNSET
    if not isinstance(used, Unset):
        json_used = used.value

    params["used"] = json_used

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/organizations/{org}/playlists".format(
            org=quote(str(org), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorModel | ListPlaylistsOutputBody:
    if response.status_code == 200:
        response_200 = ListPlaylistsOutputBody.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorModel | ListPlaylistsOutputBody]:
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
    kind: list[ListPlaylistsKindType0Item] | None | Unset = UNSET,
    used: ListPlaylistsUsed | Unset = UNSET,
) -> Response[ErrorModel | ListPlaylistsOutputBody]:
    """The organization's playlists

     Sequences of content from the library. Each is versioned: every change is a new version, and changes
    never reach screens by themselves. Needs content.read.

    Args:
        org (str): The organization's id
        kind (list[ListPlaylistsKindType0Item] | None | Unset): Only these kinds (default: all)
        used (ListPlaylistsUsed | Unset): Only what something uses (yes) or nothing does (no); see
            in_use

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | ListPlaylistsOutputBody]
    """

    kwargs = _get_kwargs(
        org=org,
        kind=kind,
        used=used,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org: str,
    *,
    client: AuthenticatedClient,
    kind: list[ListPlaylistsKindType0Item] | None | Unset = UNSET,
    used: ListPlaylistsUsed | Unset = UNSET,
) -> ErrorModel | ListPlaylistsOutputBody | None:
    """The organization's playlists

     Sequences of content from the library. Each is versioned: every change is a new version, and changes
    never reach screens by themselves. Needs content.read.

    Args:
        org (str): The organization's id
        kind (list[ListPlaylistsKindType0Item] | None | Unset): Only these kinds (default: all)
        used (ListPlaylistsUsed | Unset): Only what something uses (yes) or nothing does (no); see
            in_use

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | ListPlaylistsOutputBody
    """

    return sync_detailed(
        org=org,
        client=client,
        kind=kind,
        used=used,
    ).parsed


async def asyncio_detailed(
    org: str,
    *,
    client: AuthenticatedClient,
    kind: list[ListPlaylistsKindType0Item] | None | Unset = UNSET,
    used: ListPlaylistsUsed | Unset = UNSET,
) -> Response[ErrorModel | ListPlaylistsOutputBody]:
    """The organization's playlists

     Sequences of content from the library. Each is versioned: every change is a new version, and changes
    never reach screens by themselves. Needs content.read.

    Args:
        org (str): The organization's id
        kind (list[ListPlaylistsKindType0Item] | None | Unset): Only these kinds (default: all)
        used (ListPlaylistsUsed | Unset): Only what something uses (yes) or nothing does (no); see
            in_use

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | ListPlaylistsOutputBody]
    """

    kwargs = _get_kwargs(
        org=org,
        kind=kind,
        used=used,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org: str,
    *,
    client: AuthenticatedClient,
    kind: list[ListPlaylistsKindType0Item] | None | Unset = UNSET,
    used: ListPlaylistsUsed | Unset = UNSET,
) -> ErrorModel | ListPlaylistsOutputBody | None:
    """The organization's playlists

     Sequences of content from the library. Each is versioned: every change is a new version, and changes
    never reach screens by themselves. Needs content.read.

    Args:
        org (str): The organization's id
        kind (list[ListPlaylistsKindType0Item] | None | Unset): Only these kinds (default: all)
        used (ListPlaylistsUsed | Unset): Only what something uses (yes) or nothing does (no); see
            in_use

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | ListPlaylistsOutputBody
    """

    return (
        await asyncio_detailed(
            org=org,
            client=client,
            kind=kind,
            used=used,
        )
    ).parsed
