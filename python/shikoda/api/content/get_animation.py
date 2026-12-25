from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.animation import Animation
from ...models.error_model import ErrorModel
from ...types import Response


def _get_kwargs(
    org: str,
    animation: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/organizations/{org}/animations/{animation}".format(
            org=quote(str(org), safe=""),
            animation=quote(str(animation), safe=""),
        ),
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Animation | ErrorModel:
    if response.status_code == 200:
        response_200 = Animation.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Animation | ErrorModel]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org: str,
    animation: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[Animation | ErrorModel]:
    """An animation

    Args:
        org (str): The organization's id
        animation (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Animation | ErrorModel]
    """

    kwargs = _get_kwargs(
        org=org,
        animation=animation,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org: str,
    animation: UUID,
    *,
    client: AuthenticatedClient,
) -> Animation | ErrorModel | None:
    """An animation

    Args:
        org (str): The organization's id
        animation (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Animation | ErrorModel
    """

    return sync_detailed(
        org=org,
        animation=animation,
        client=client,
    ).parsed


async def asyncio_detailed(
    org: str,
    animation: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[Animation | ErrorModel]:
    """An animation

    Args:
        org (str): The organization's id
        animation (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Animation | ErrorModel]
    """

    kwargs = _get_kwargs(
        org=org,
        animation=animation,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org: str,
    animation: UUID,
    *,
    client: AuthenticatedClient,
) -> Animation | ErrorModel | None:
    """An animation

    Args:
        org (str): The organization's id
        animation (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Animation | ErrorModel
    """

    return (
        await asyncio_detailed(
            org=org,
            animation=animation,
            client=client,
        )
    ).parsed
