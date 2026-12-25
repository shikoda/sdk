from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.list_walls_output_body import ListWallsOutputBody
from ...types import Response


def _get_kwargs(
    org: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/organizations/{org}/walls".format(
            org=quote(str(org), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorModel | ListWallsOutputBody:
    if response.status_code == 200:
        response_200 = ListWallsOutputBody.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorModel | ListWallsOutputBody]:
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
) -> Response[ErrorModel | ListWallsOutputBody]:
    """The organization's video walls

     A video wall is screens at one location arranged on a canvas (pixels), one tile each, showing one
    picture together: every screen plays the same thing in step and draws its tile of it. Deploy to the
    wall (wall_ids): its screens show what reaches the wall, its location or everywhere, never a
    deployment of their own. The ones at locations you can see screens at. Needs screens.read.

    Args:
        org (str): The organization's id

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | ListWallsOutputBody]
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
) -> ErrorModel | ListWallsOutputBody | None:
    """The organization's video walls

     A video wall is screens at one location arranged on a canvas (pixels), one tile each, showing one
    picture together: every screen plays the same thing in step and draws its tile of it. Deploy to the
    wall (wall_ids): its screens show what reaches the wall, its location or everywhere, never a
    deployment of their own. The ones at locations you can see screens at. Needs screens.read.

    Args:
        org (str): The organization's id

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | ListWallsOutputBody
    """

    return sync_detailed(
        org=org,
        client=client,
    ).parsed


async def asyncio_detailed(
    org: str,
    *,
    client: AuthenticatedClient,
) -> Response[ErrorModel | ListWallsOutputBody]:
    """The organization's video walls

     A video wall is screens at one location arranged on a canvas (pixels), one tile each, showing one
    picture together: every screen plays the same thing in step and draws its tile of it. Deploy to the
    wall (wall_ids): its screens show what reaches the wall, its location or everywhere, never a
    deployment of their own. The ones at locations you can see screens at. Needs screens.read.

    Args:
        org (str): The organization's id

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | ListWallsOutputBody]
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
) -> ErrorModel | ListWallsOutputBody | None:
    """The organization's video walls

     A video wall is screens at one location arranged on a canvas (pixels), one tile each, showing one
    picture together: every screen plays the same thing in step and draws its tile of it. Deploy to the
    wall (wall_ids): its screens show what reaches the wall, its location or everywhere, never a
    deployment of their own. The ones at locations you can see screens at. Needs screens.read.

    Args:
        org (str): The organization's id

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | ListWallsOutputBody
    """

    return (
        await asyncio_detailed(
            org=org,
            client=client,
        )
    ).parsed
