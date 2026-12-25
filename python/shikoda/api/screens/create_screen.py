from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.create_screen_input_body import CreateScreenInputBody
from ...models.error_model import ErrorModel
from ...models.pairing_key_output_body import PairingKeyOutputBody
from ...types import Response


def _get_kwargs(
    org: str,
    *,
    body: CreateScreenInputBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/organizations/{org}/screens".format(
            org=quote(str(org), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorModel | PairingKeyOutputBody:
    if response.status_code == 201:
        response_201 = PairingKeyOutputBody.from_dict(response.json())

        return response_201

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
    *,
    client: AuthenticatedClient,
    body: CreateScreenInputBody,
) -> Response[ErrorModel | PairingKeyOutputBody]:
    """Add a screen

     At one of the organization's locations. With `pairing_code`, the code a player shows while it plays
    no screen, the screen is made with that player on it (status active). Without, it waits for a player
    (status pending): typing the pairing key in the response on a player binds it to this screen. The
    key is shown only here, works once and expires in 7 days; make a new one with create-screen-pairing-
    key. Owner, admins and members.

    Args:
        org (str): The organization's id
        body (CreateScreenInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | PairingKeyOutputBody]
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
    body: CreateScreenInputBody,
) -> ErrorModel | PairingKeyOutputBody | None:
    """Add a screen

     At one of the organization's locations. With `pairing_code`, the code a player shows while it plays
    no screen, the screen is made with that player on it (status active). Without, it waits for a player
    (status pending): typing the pairing key in the response on a player binds it to this screen. The
    key is shown only here, works once and expires in 7 days; make a new one with create-screen-pairing-
    key. Owner, admins and members.

    Args:
        org (str): The organization's id
        body (CreateScreenInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | PairingKeyOutputBody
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
    body: CreateScreenInputBody,
) -> Response[ErrorModel | PairingKeyOutputBody]:
    """Add a screen

     At one of the organization's locations. With `pairing_code`, the code a player shows while it plays
    no screen, the screen is made with that player on it (status active). Without, it waits for a player
    (status pending): typing the pairing key in the response on a player binds it to this screen. The
    key is shown only here, works once and expires in 7 days; make a new one with create-screen-pairing-
    key. Owner, admins and members.

    Args:
        org (str): The organization's id
        body (CreateScreenInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | PairingKeyOutputBody]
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
    body: CreateScreenInputBody,
) -> ErrorModel | PairingKeyOutputBody | None:
    """Add a screen

     At one of the organization's locations. With `pairing_code`, the code a player shows while it plays
    no screen, the screen is made with that player on it (status active). Without, it waits for a player
    (status pending): typing the pairing key in the response on a player binds it to this screen. The
    key is shown only here, works once and expires in 7 days; make a new one with create-screen-pairing-
    key. Owner, admins and members.

    Args:
        org (str): The organization's id
        body (CreateScreenInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | PairingKeyOutputBody
    """

    return (
        await asyncio_detailed(
            org=org,
            client=client,
            body=body,
        )
    ).parsed
