from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.list_screenshots_output_body import ListScreenshotsOutputBody
from ...types import UNSET, Response, Unset


def _get_kwargs(
    org: str,
    *,
    screen_id: list[str] | None | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_screen_id: list[str] | None | Unset
    if isinstance(screen_id, Unset):
        json_screen_id = UNSET
    elif isinstance(screen_id, list):
        json_screen_id = screen_id

    else:
        json_screen_id = screen_id
    params["screen_id"] = json_screen_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/organizations/{org}/screenshots".format(
            org=quote(str(org), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorModel | ListScreenshotsOutputBody:
    if response.status_code == 200:
        response_200 = ListScreenshotsOutputBody.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorModel | ListScreenshotsOutputBody]:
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
    screen_id: list[str] | None | Unset = UNSET,
) -> Response[ErrorModel | ListScreenshotsOutputBody]:
    """Screens' latest screenshots

     The latest screenshot of every screen that has one, where you may control screens (as get-screen-
    screenshot): where each is for the next hour, when it was taken and what it shows. screen_id limits
    it to those screens. Owner, admins and members.

    Args:
        org (str): The organization's id
        screen_id (list[str] | None | Unset): Only these screens (repeat, or comma-separate)

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | ListScreenshotsOutputBody]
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
    *,
    client: AuthenticatedClient,
    screen_id: list[str] | None | Unset = UNSET,
) -> ErrorModel | ListScreenshotsOutputBody | None:
    """Screens' latest screenshots

     The latest screenshot of every screen that has one, where you may control screens (as get-screen-
    screenshot): where each is for the next hour, when it was taken and what it shows. screen_id limits
    it to those screens. Owner, admins and members.

    Args:
        org (str): The organization's id
        screen_id (list[str] | None | Unset): Only these screens (repeat, or comma-separate)

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | ListScreenshotsOutputBody
    """

    return sync_detailed(
        org=org,
        client=client,
        screen_id=screen_id,
    ).parsed


async def asyncio_detailed(
    org: str,
    *,
    client: AuthenticatedClient,
    screen_id: list[str] | None | Unset = UNSET,
) -> Response[ErrorModel | ListScreenshotsOutputBody]:
    """Screens' latest screenshots

     The latest screenshot of every screen that has one, where you may control screens (as get-screen-
    screenshot): where each is for the next hour, when it was taken and what it shows. screen_id limits
    it to those screens. Owner, admins and members.

    Args:
        org (str): The organization's id
        screen_id (list[str] | None | Unset): Only these screens (repeat, or comma-separate)

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | ListScreenshotsOutputBody]
    """

    kwargs = _get_kwargs(
        org=org,
        screen_id=screen_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org: str,
    *,
    client: AuthenticatedClient,
    screen_id: list[str] | None | Unset = UNSET,
) -> ErrorModel | ListScreenshotsOutputBody | None:
    """Screens' latest screenshots

     The latest screenshot of every screen that has one, where you may control screens (as get-screen-
    screenshot): where each is for the next hour, when it was taken and what it shows. screen_id limits
    it to those screens. Owner, admins and members.

    Args:
        org (str): The organization's id
        screen_id (list[str] | None | Unset): Only these screens (repeat, or comma-separate)

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | ListScreenshotsOutputBody
    """

    return (
        await asyncio_detailed(
            org=org,
            client=client,
            screen_id=screen_id,
        )
    ).parsed
