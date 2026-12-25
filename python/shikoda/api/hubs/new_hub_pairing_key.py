from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.hub_key_output_body import HubKeyOutputBody
from ...types import Response


def _get_kwargs(
    org: str,
    hub: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/organizations/{org}/hubs/{hub}/pairing-key".format(
            org=quote(str(org), safe=""),
            hub=quote(str(hub), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorModel | HubKeyOutputBody:
    if response.status_code == 200:
        response_200 = HubKeyOutputBody.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorModel | HubKeyOutputBody]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org: str,
    hub: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[ErrorModel | HubKeyOutputBody]:
    """Make a new pairing key for a hub

     For a hub that lost its key, or a new box in its place: the next key to pair replaces the one there.
    Needs screens.write.

    Args:
        org (str): The organization's id
        hub (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | HubKeyOutputBody]
    """

    kwargs = _get_kwargs(
        org=org,
        hub=hub,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org: str,
    hub: UUID,
    *,
    client: AuthenticatedClient,
) -> ErrorModel | HubKeyOutputBody | None:
    """Make a new pairing key for a hub

     For a hub that lost its key, or a new box in its place: the next key to pair replaces the one there.
    Needs screens.write.

    Args:
        org (str): The organization's id
        hub (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | HubKeyOutputBody
    """

    return sync_detailed(
        org=org,
        hub=hub,
        client=client,
    ).parsed


async def asyncio_detailed(
    org: str,
    hub: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[ErrorModel | HubKeyOutputBody]:
    """Make a new pairing key for a hub

     For a hub that lost its key, or a new box in its place: the next key to pair replaces the one there.
    Needs screens.write.

    Args:
        org (str): The organization's id
        hub (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | HubKeyOutputBody]
    """

    kwargs = _get_kwargs(
        org=org,
        hub=hub,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org: str,
    hub: UUID,
    *,
    client: AuthenticatedClient,
) -> ErrorModel | HubKeyOutputBody | None:
    """Make a new pairing key for a hub

     For a hub that lost its key, or a new box in its place: the next key to pair replaces the one there.
    Needs screens.write.

    Args:
        org (str): The organization's id
        hub (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | HubKeyOutputBody
    """

    return (
        await asyncio_detailed(
            org=org,
            hub=hub,
            client=client,
        )
    ).parsed
