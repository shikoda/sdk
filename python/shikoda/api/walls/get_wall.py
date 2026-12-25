from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.wall import Wall
from ...types import Response


def _get_kwargs(
    org: str,
    wall_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/organizations/{org}/walls/{wall_id}".format(
            org=quote(str(org), safe=""),
            wall_id=quote(str(wall_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> ErrorModel | Wall:
    if response.status_code == 200:
        response_200 = Wall.from_dict(response.json())

        return response_200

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
    wall_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[ErrorModel | Wall]:
    """Get a video wall

     Its canvas and tiles, with each tile's screen.

    Args:
        org (str): The organization's id
        wall_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | Wall]
    """

    kwargs = _get_kwargs(
        org=org,
        wall_id=wall_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org: str,
    wall_id: UUID,
    *,
    client: AuthenticatedClient,
) -> ErrorModel | Wall | None:
    """Get a video wall

     Its canvas and tiles, with each tile's screen.

    Args:
        org (str): The organization's id
        wall_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | Wall
    """

    return sync_detailed(
        org=org,
        wall_id=wall_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    org: str,
    wall_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[ErrorModel | Wall]:
    """Get a video wall

     Its canvas and tiles, with each tile's screen.

    Args:
        org (str): The organization's id
        wall_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | Wall]
    """

    kwargs = _get_kwargs(
        org=org,
        wall_id=wall_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org: str,
    wall_id: UUID,
    *,
    client: AuthenticatedClient,
) -> ErrorModel | Wall | None:
    """Get a video wall

     Its canvas and tiles, with each tile's screen.

    Args:
        org (str): The organization's id
        wall_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | Wall
    """

    return (
        await asyncio_detailed(
            org=org,
            wall_id=wall_id,
            client=client,
        )
    ).parsed
