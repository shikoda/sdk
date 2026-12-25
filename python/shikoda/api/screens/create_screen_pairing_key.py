from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.pairing_key_output_body import PairingKeyOutputBody
from ...types import Response


def _get_kwargs(
    org: str,
    screen_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/organizations/{org}/screens/{screen_id}/pairing-key".format(
            org=quote(str(org), safe=""),
            screen_id=quote(str(screen_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorModel | PairingKeyOutputBody:
    if response.status_code == 200:
        response_200 = PairingKeyOutputBody.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorModel | PairingKeyOutputBody]:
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
) -> Response[ErrorModel | PairingKeyOutputBody]:
    """Make a new pairing key

     For a screen waiting for a player, or to put another player in place of the one it has: when a
    player types it, the screen's old player is revoked. The previous key stops working. Shown only
    here; works once and expires in 7 days. Owner, admins and members. 409 for revoked screens.

    Args:
        org (str): The organization's id
        screen_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | PairingKeyOutputBody]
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
) -> ErrorModel | PairingKeyOutputBody | None:
    """Make a new pairing key

     For a screen waiting for a player, or to put another player in place of the one it has: when a
    player types it, the screen's old player is revoked. The previous key stops working. Shown only
    here; works once and expires in 7 days. Owner, admins and members. 409 for revoked screens.

    Args:
        org (str): The organization's id
        screen_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | PairingKeyOutputBody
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
) -> Response[ErrorModel | PairingKeyOutputBody]:
    """Make a new pairing key

     For a screen waiting for a player, or to put another player in place of the one it has: when a
    player types it, the screen's old player is revoked. The previous key stops working. Shown only
    here; works once and expires in 7 days. Owner, admins and members. 409 for revoked screens.

    Args:
        org (str): The organization's id
        screen_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | PairingKeyOutputBody]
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
) -> ErrorModel | PairingKeyOutputBody | None:
    """Make a new pairing key

     For a screen waiting for a player, or to put another player in place of the one it has: when a
    player types it, the screen's old player is revoked. The previous key stops working. Shown only
    here; works once and expires in 7 days. Owner, admins and members. 409 for revoked screens.

    Args:
        org (str): The organization's id
        screen_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | PairingKeyOutputBody
    """

    return (
        await asyncio_detailed(
            org=org,
            screen_id=screen_id,
            client=client,
        )
    ).parsed
