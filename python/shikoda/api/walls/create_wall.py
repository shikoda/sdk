from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.wall import Wall
from ...models.wall_body import WallBody
from ...types import Response


def _get_kwargs(
    org: str,
    *,
    body: WallBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/organizations/{org}/walls".format(
            org=quote(str(org), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> ErrorModel | Wall:
    if response.status_code == 201:
        response_201 = Wall.from_dict(response.json())

        return response_201

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[ErrorModel | Wall]:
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
    body: WallBody,
) -> Response[ErrorModel | Wall]:
    """Make a video wall

     A video wall is screens at one location arranged on a canvas (pixels), one tile each, showing one
    picture together: every screen plays the same thing in step and draws its tile of it. Deploy to the
    wall (wall_ids): its screens show what reaches the wall, its location or everywhere, never a
    deployment of their own. Give a grid (columns, rows, a tile's size and the bezel between tiles, in
    pixels) and the screens row by row ("" leaves a cell empty), or the canvas and its tiles. Needs
    screens.write at the location.

    Args:
        org (str): The organization's id
        body (WallBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | Wall]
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
    body: WallBody,
) -> ErrorModel | Wall | None:
    """Make a video wall

     A video wall is screens at one location arranged on a canvas (pixels), one tile each, showing one
    picture together: every screen plays the same thing in step and draws its tile of it. Deploy to the
    wall (wall_ids): its screens show what reaches the wall, its location or everywhere, never a
    deployment of their own. Give a grid (columns, rows, a tile's size and the bezel between tiles, in
    pixels) and the screens row by row ("" leaves a cell empty), or the canvas and its tiles. Needs
    screens.write at the location.

    Args:
        org (str): The organization's id
        body (WallBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | Wall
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
    body: WallBody,
) -> Response[ErrorModel | Wall]:
    """Make a video wall

     A video wall is screens at one location arranged on a canvas (pixels), one tile each, showing one
    picture together: every screen plays the same thing in step and draws its tile of it. Deploy to the
    wall (wall_ids): its screens show what reaches the wall, its location or everywhere, never a
    deployment of their own. Give a grid (columns, rows, a tile's size and the bezel between tiles, in
    pixels) and the screens row by row ("" leaves a cell empty), or the canvas and its tiles. Needs
    screens.write at the location.

    Args:
        org (str): The organization's id
        body (WallBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | Wall]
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
    body: WallBody,
) -> ErrorModel | Wall | None:
    """Make a video wall

     A video wall is screens at one location arranged on a canvas (pixels), one tile each, showing one
    picture together: every screen plays the same thing in step and draws its tile of it. Deploy to the
    wall (wall_ids): its screens show what reaches the wall, its location or everywhere, never a
    deployment of their own. Give a grid (columns, rows, a tile's size and the bezel between tiles, in
    pixels) and the screens row by row ("" leaves a cell empty), or the canvas and its tiles. Needs
    screens.write at the location.

    Args:
        org (str): The organization's id
        body (WallBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | Wall
    """

    return (
        await asyncio_detailed(
            org=org,
            client=client,
            body=body,
        )
    ).parsed
