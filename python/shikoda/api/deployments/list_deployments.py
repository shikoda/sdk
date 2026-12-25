from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.list_deployments_output_body import ListDeploymentsOutputBody
from ...models.list_deployments_state import ListDeploymentsState
from ...types import UNSET, Response, Unset


def _get_kwargs(
    org: str,
    *,
    state: ListDeploymentsState | Unset = UNSET,
    playlist_id: UUID | Unset = UNSET,
    location_id: UUID | Unset = UNSET,
    screen_id: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_state: str | Unset = UNSET
    if not isinstance(state, Unset):
        json_state = state.value

    params["state"] = json_state

    json_playlist_id: str | Unset = UNSET
    if not isinstance(playlist_id, Unset):
        json_playlist_id = str(playlist_id)
    params["playlist_id"] = json_playlist_id

    json_location_id: str | Unset = UNSET
    if not isinstance(location_id, Unset):
        json_location_id = str(location_id)
    params["location_id"] = json_location_id

    params["screen_id"] = screen_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/organizations/{org}/deployments".format(
            org=quote(str(org), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorModel | ListDeploymentsOutputBody:
    if response.status_code == 200:
        response_200 = ListDeploymentsOutputBody.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorModel | ListDeploymentsOutputBody]:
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
    state: ListDeploymentsState | Unset = UNSET,
    playlist_id: UUID | Unset = UNSET,
    location_id: UUID | Unset = UNSET,
    screen_id: str | Unset = UNSET,
) -> Response[ErrorModel | ListDeploymentsOutputBody]:
    """The organization's deployments

     What screens show: each deployment puts a playlist or a content item on screens (the latest version,
    taking each new one as it's saved, or just one version) (everywhere, at locations, or on screens),
    from a time until a time or until it's stopped. A screen shows the one in effect for it with the
    highest priority (alerts, maintenance, then override, high, normal), then that started last. Newest
    first (with screen_id and state live: the screen's stack, the winner first), the 200 latest; the
    ones reaching places you can see. Needs screens.read.

    Args:
        org (str): The organization's id
        state (ListDeploymentsState | Unset): Only these
        playlist_id (UUID | Unset): Only this playlist's
        location_id (UUID | Unset): Only those reaching this location (or screens there)
        screen_id (str | Unset): Only those reaching this screen; with state live, in the order
            they win there (the first shows, unless it's a schedule between its slots: then the next)

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | ListDeploymentsOutputBody]
    """

    kwargs = _get_kwargs(
        org=org,
        state=state,
        playlist_id=playlist_id,
        location_id=location_id,
        screen_id=screen_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org: str,
    *,
    client: AuthenticatedClient,
    state: ListDeploymentsState | Unset = UNSET,
    playlist_id: UUID | Unset = UNSET,
    location_id: UUID | Unset = UNSET,
    screen_id: str | Unset = UNSET,
) -> ErrorModel | ListDeploymentsOutputBody | None:
    """The organization's deployments

     What screens show: each deployment puts a playlist or a content item on screens (the latest version,
    taking each new one as it's saved, or just one version) (everywhere, at locations, or on screens),
    from a time until a time or until it's stopped. A screen shows the one in effect for it with the
    highest priority (alerts, maintenance, then override, high, normal), then that started last. Newest
    first (with screen_id and state live: the screen's stack, the winner first), the 200 latest; the
    ones reaching places you can see. Needs screens.read.

    Args:
        org (str): The organization's id
        state (ListDeploymentsState | Unset): Only these
        playlist_id (UUID | Unset): Only this playlist's
        location_id (UUID | Unset): Only those reaching this location (or screens there)
        screen_id (str | Unset): Only those reaching this screen; with state live, in the order
            they win there (the first shows, unless it's a schedule between its slots: then the next)

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | ListDeploymentsOutputBody
    """

    return sync_detailed(
        org=org,
        client=client,
        state=state,
        playlist_id=playlist_id,
        location_id=location_id,
        screen_id=screen_id,
    ).parsed


async def asyncio_detailed(
    org: str,
    *,
    client: AuthenticatedClient,
    state: ListDeploymentsState | Unset = UNSET,
    playlist_id: UUID | Unset = UNSET,
    location_id: UUID | Unset = UNSET,
    screen_id: str | Unset = UNSET,
) -> Response[ErrorModel | ListDeploymentsOutputBody]:
    """The organization's deployments

     What screens show: each deployment puts a playlist or a content item on screens (the latest version,
    taking each new one as it's saved, or just one version) (everywhere, at locations, or on screens),
    from a time until a time or until it's stopped. A screen shows the one in effect for it with the
    highest priority (alerts, maintenance, then override, high, normal), then that started last. Newest
    first (with screen_id and state live: the screen's stack, the winner first), the 200 latest; the
    ones reaching places you can see. Needs screens.read.

    Args:
        org (str): The organization's id
        state (ListDeploymentsState | Unset): Only these
        playlist_id (UUID | Unset): Only this playlist's
        location_id (UUID | Unset): Only those reaching this location (or screens there)
        screen_id (str | Unset): Only those reaching this screen; with state live, in the order
            they win there (the first shows, unless it's a schedule between its slots: then the next)

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | ListDeploymentsOutputBody]
    """

    kwargs = _get_kwargs(
        org=org,
        state=state,
        playlist_id=playlist_id,
        location_id=location_id,
        screen_id=screen_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org: str,
    *,
    client: AuthenticatedClient,
    state: ListDeploymentsState | Unset = UNSET,
    playlist_id: UUID | Unset = UNSET,
    location_id: UUID | Unset = UNSET,
    screen_id: str | Unset = UNSET,
) -> ErrorModel | ListDeploymentsOutputBody | None:
    """The organization's deployments

     What screens show: each deployment puts a playlist or a content item on screens (the latest version,
    taking each new one as it's saved, or just one version) (everywhere, at locations, or on screens),
    from a time until a time or until it's stopped. A screen shows the one in effect for it with the
    highest priority (alerts, maintenance, then override, high, normal), then that started last. Newest
    first (with screen_id and state live: the screen's stack, the winner first), the 200 latest; the
    ones reaching places you can see. Needs screens.read.

    Args:
        org (str): The organization's id
        state (ListDeploymentsState | Unset): Only these
        playlist_id (UUID | Unset): Only this playlist's
        location_id (UUID | Unset): Only those reaching this location (or screens there)
        screen_id (str | Unset): Only those reaching this screen; with state live, in the order
            they win there (the first shows, unless it's a schedule between its slots: then the next)

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | ListDeploymentsOutputBody
    """

    return (
        await asyncio_detailed(
            org=org,
            client=client,
            state=state,
            playlist_id=playlist_id,
            location_id=location_id,
            screen_id=screen_id,
        )
    ).parsed
