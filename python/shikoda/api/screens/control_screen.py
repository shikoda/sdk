from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.command_output_body import CommandOutputBody
from ...models.control_screen_input_body import ControlScreenInputBody
from ...models.error_model import ErrorModel
from ...types import Response


def _get_kwargs(
    org: str,
    screen_id: str,
    *,
    body: ControlScreenInputBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/organizations/{org}/screens/{screen_id}/control".format(
            org=quote(str(org), safe=""),
            screen_id=quote(str(screen_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> CommandOutputBody | ErrorModel:
    if response.status_code == 202:
        response_202 = CommandOutputBody.from_dict(response.json())

        return response_202

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[CommandOutputBody | ErrorModel]:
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
    body: ControlScreenInputBody,
) -> Response[CommandOutputBody | ErrorModel]:
    """Control a screen

     Tell its player to change its volume, mute or unmute, turn the display on or off, go full screen or
    into a window and show or hide the cursor (desktop players), reboot, restart the app, reload the
    player, take a screenshot (get-screen-screenshot shows it) or send its log (get-screen-logs shows
    it); each at most once every 10 seconds per screen (429 sooner). Only what the player says it
    supports (the screen's controls), and only while it's online: 409 otherwise. The player picks it up
    within a second or two; get-screen-command says how it went. Owner, admins and members.

    Args:
        org (str): The organization's id
        screen_id (str):
        body (ControlScreenInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CommandOutputBody | ErrorModel]
    """

    kwargs = _get_kwargs(
        org=org,
        screen_id=screen_id,
        body=body,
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
    body: ControlScreenInputBody,
) -> CommandOutputBody | ErrorModel | None:
    """Control a screen

     Tell its player to change its volume, mute or unmute, turn the display on or off, go full screen or
    into a window and show or hide the cursor (desktop players), reboot, restart the app, reload the
    player, take a screenshot (get-screen-screenshot shows it) or send its log (get-screen-logs shows
    it); each at most once every 10 seconds per screen (429 sooner). Only what the player says it
    supports (the screen's controls), and only while it's online: 409 otherwise. The player picks it up
    within a second or two; get-screen-command says how it went. Owner, admins and members.

    Args:
        org (str): The organization's id
        screen_id (str):
        body (ControlScreenInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CommandOutputBody | ErrorModel
    """

    return sync_detailed(
        org=org,
        screen_id=screen_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    org: str,
    screen_id: str,
    *,
    client: AuthenticatedClient,
    body: ControlScreenInputBody,
) -> Response[CommandOutputBody | ErrorModel]:
    """Control a screen

     Tell its player to change its volume, mute or unmute, turn the display on or off, go full screen or
    into a window and show or hide the cursor (desktop players), reboot, restart the app, reload the
    player, take a screenshot (get-screen-screenshot shows it) or send its log (get-screen-logs shows
    it); each at most once every 10 seconds per screen (429 sooner). Only what the player says it
    supports (the screen's controls), and only while it's online: 409 otherwise. The player picks it up
    within a second or two; get-screen-command says how it went. Owner, admins and members.

    Args:
        org (str): The organization's id
        screen_id (str):
        body (ControlScreenInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CommandOutputBody | ErrorModel]
    """

    kwargs = _get_kwargs(
        org=org,
        screen_id=screen_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org: str,
    screen_id: str,
    *,
    client: AuthenticatedClient,
    body: ControlScreenInputBody,
) -> CommandOutputBody | ErrorModel | None:
    """Control a screen

     Tell its player to change its volume, mute or unmute, turn the display on or off, go full screen or
    into a window and show or hide the cursor (desktop players), reboot, restart the app, reload the
    player, take a screenshot (get-screen-screenshot shows it) or send its log (get-screen-logs shows
    it); each at most once every 10 seconds per screen (429 sooner). Only what the player says it
    supports (the screen's controls), and only while it's online: 409 otherwise. The player picks it up
    within a second or two; get-screen-command says how it went. Owner, admins and members.

    Args:
        org (str): The organization's id
        screen_id (str):
        body (ControlScreenInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CommandOutputBody | ErrorModel
    """

    return (
        await asyncio_detailed(
            org=org,
            screen_id=screen_id,
            client=client,
            body=body,
        )
    ).parsed
