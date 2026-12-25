from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.preview_output_body import PreviewOutputBody
from ...types import Response


def _get_kwargs(
    org: str,
    screen_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/organizations/{org}/screens/{screen_id}/preview".format(
            org=quote(str(org), safe=""),
            screen_id=quote(str(screen_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorModel | PreviewOutputBody:
    if response.status_code == 200:
        response_200 = PreviewOutputBody.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorModel | PreviewOutputBody]:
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
) -> Response[ErrorModel | PreviewOutputBody]:
    """Preview a screen

     A token for the web player to show in a browser what this screen shows, as it changes, without being
    the screen: it reads the screen's playlist, schedule and data from the Player API (Authorization:
    Bearer <token>) and sends nothing back. Works for 8 hours. Anyone who can see the screen.

    Args:
        org (str): The organization's id
        screen_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | PreviewOutputBody]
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
) -> ErrorModel | PreviewOutputBody | None:
    """Preview a screen

     A token for the web player to show in a browser what this screen shows, as it changes, without being
    the screen: it reads the screen's playlist, schedule and data from the Player API (Authorization:
    Bearer <token>) and sends nothing back. Works for 8 hours. Anyone who can see the screen.

    Args:
        org (str): The organization's id
        screen_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | PreviewOutputBody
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
) -> Response[ErrorModel | PreviewOutputBody]:
    """Preview a screen

     A token for the web player to show in a browser what this screen shows, as it changes, without being
    the screen: it reads the screen's playlist, schedule and data from the Player API (Authorization:
    Bearer <token>) and sends nothing back. Works for 8 hours. Anyone who can see the screen.

    Args:
        org (str): The organization's id
        screen_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | PreviewOutputBody]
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
) -> ErrorModel | PreviewOutputBody | None:
    """Preview a screen

     A token for the web player to show in a browser what this screen shows, as it changes, without being
    the screen: it reads the screen's playlist, schedule and data from the Player API (Authorization:
    Bearer <token>) and sends nothing back. Works for 8 hours. Anyone who can see the screen.

    Args:
        org (str): The organization's id
        screen_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | PreviewOutputBody
    """

    return (
        await asyncio_detailed(
            org=org,
            screen_id=screen_id,
            client=client,
        )
    ).parsed
